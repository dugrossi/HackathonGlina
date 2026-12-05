"""Regressão da verificação de produção; nenhuma chamada de rede real."""
import hashlib
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.verificar_demo_publica import ARQUIVOS, ROTAS, auditar, validar_ancora, obter, SemRedirecionar, hashes_referencia

CONTRATO = "0x" + "a" * 40
ANCORA = {"rede": "sepolia", "chain_id_esperado": 11155111, "configurada": True,
          "automatica_configurada": True, "contrato_configurado": CONTRATO,
          "explorador_contrato": "https://sepolia.etherscan.io/address/" + CONTRATO}


class VerificacaoPublica(unittest.TestCase):
    def test_ancora_aceita_somente_campos_publicos(self):
        self.assertEqual(validar_ancora(ANCORA), ANCORA)
        for alteracao in ({"chave_privada": "segredo-ficticio"}, {"rede": "mainnet"},
                           {"chain_id_esperado": "11155111"}, {"configurada": 1},
                           {"explorador_contrato": "https://host.invalid/"},
                           {"contrato_configurado": "0x" + "0" * 40},
                           {"configurada": False}, {"contrato_configurado": None}):
            with self.subTest(alteracao=alteracao), self.assertRaises(ValueError):
                validar_ancora(ANCORA | alteracao)
        self.assertFalse(validar_ancora(ANCORA | {
            "configurada": False, "automatica_configurada": False,
            "contrato_configurado": None, "explorador_contrato": None})["configurada"])

    def test_auditoria_restringe_rotas_e_diferencia_revisoes(self):
        with TemporaryDirectory() as tmp:
            dist = Path(tmp)
            for rota, nome in ARQUIVOS.items():
                (dist / nome).write_bytes(rota.encode())
            chamadas = []
            respostas = {r: r.encode() for r in ARQUIVOS}
            respostas.update({"/api/saude": b'{"ok":true}',
                              "/openapi.json": json.dumps({"paths": {r: {"get": {}} for r in ROTAS}}).encode(),
                              "/api/publico/ancora": json.dumps(ANCORA).encode()})
            def get(rota, limite=3_000_000):
                chamadas.append(rota)
                return respostas[rota]
            self.assertEqual(auditar(get, dist, exigir_igualdade=True, exigir_ancora=True)[0], 0)
            self.assertEqual(set(chamadas), set(respostas))
            respostas["/app.js"] = b"versao anterior"
            codigo, linhas = auditar(get, dist)
            self.assertEqual(codigo, 0)
            self.assertIn("Não foi feito deploy", "\n".join(linhas))
            self.assertEqual(auditar(get, dist, exigir_igualdade=True)[0], 1)
            referencia = {r: hashlib.sha256(respostas[r]).digest() for r in ARQUIVOS}
            codigo, linhas = auditar(get, dist, referencia=referencia)
            self.assertEqual(codigo, 0)
            self.assertIn("| /app.js | Não | Sim |", linhas)
            respostas["/styles.css"] = b"inesperado"
            self.assertEqual(auditar(get, dist, referencia=referencia)[0], 1)
            respostas["/styles.css"] = b"/styles.css"
            respostas["/api/publico/ancora"] = json.dumps(ANCORA | {"extra": "segredo-ficticio"}).encode()
            codigo, linhas = auditar(get, dist)
            self.assertEqual(codigo, 1)
            self.assertNotIn("segredo-ficticio", "\n".join(linhas))

    def test_recusa_rotas_e_redirecionamentos_antes_da_rede(self):
        with self.assertRaises(ValueError):
            obter("/api/demo/sandbox")
        with self.assertRaises(ValueError):
            hashes_referencia("main")
        self.assertIsNone(SemRedirecionar().redirect_request(None, None, 302, "", {}, "https://host.invalid"))


if __name__ == "__main__":
    unittest.main()
