"""Verificação pública, somente GET. Não cria sandbox nem aciona a blockchain."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

BASE = "https://cartorio-digital-p2f1.onrender.com"
RAIZ = Path(__file__).resolve().parents[1]
ARQUIVOS = {"/": "index.html", "/app.js": "app.js", "/styles.css": "styles.css"}
CHAVES = {"rede", "chain_id_esperado", "configurada", "automatica_configurada",
          "contrato_configurado", "explorador_contrato"}
ROTAS = {"/api/saude", "/api/publico/ancora"}


class SemRedirecionar(urllib.request.HTTPRedirectHandler):
    """Nunca segue redirecionamento, nem para outro host nem para outra rota."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def obter(rota: str, limite: int = 3_000_000) -> bytes:
    if rota not in {*ARQUIVOS, *ROTAS, "/openapi.json"}:
        raise ValueError("Rota não autorizada para a verificação pública.")
    req = urllib.request.Request(BASE + rota, method="GET", headers={
        "User-Agent": "MeuCartorio-VerificacaoPublica/1.0", "Accept-Encoding": "identity",
    })
    with urllib.request.build_opener(SemRedirecionar()).open(req, timeout=45) as resposta:
        if resposta.status != 200 or resposta.geturl() != BASE + rota:
            raise ValueError("Resposta HTTP ou destino inesperado.")
        dados = resposta.read(limite + 1)
    if len(dados) > limite:
        raise ValueError("Resposta acima do limite.")
    return dados


def validar_ancora(dados: object) -> dict:
    """Aceita somente o contrato público esperado; não imprime conteúdo inesperado."""
    if not isinstance(dados, dict) or set(dados) != CHAVES:
        raise ValueError("Campos públicos da âncora inesperados.")
    if dados["rede"] != "sepolia" or type(dados["chain_id_esperado"]) is not int or dados["chain_id_esperado"] != 11155111:
        raise ValueError("Rede declarada inesperada.")
    if any(type(dados[k]) is not bool for k in ("configurada", "automatica_configurada")):
        raise ValueError("Indicadores de configuração inválidos.")
    contrato = dados["contrato_configurado"]
    link = dados["explorador_contrato"]
    if contrato is None:
        if link is not None or dados["configurada"]:
            raise ValueError("Âncora sem endereço declarado válido.")
    elif (not isinstance(contrato, str) or not re.fullmatch(r"0x[0-9a-fA-F]{40}", contrato)
          or int(contrato, 16) == 0 or link != "https://sepolia.etherscan.io/address/" + contrato):
        raise ValueError("Endereço ou explorador inválido.")
    if dados["automatica_configurada"] and not dados["configurada"]:
        raise ValueError("Configuração automática sem âncora ativa.")
    return dados


def hashes_referencia(commit: str) -> dict[str, bytes]:
    """Extrai hashes de um commit explicitamente indicado, sem alterar o checkout."""
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("Informe um SHA completo de commit.")
    return {
        rota: hashlib.sha256(subprocess.check_output(
            ["git", "-C", str(RAIZ), "show", f"{commit}:frontend/dist/{nome}"],
            stderr=subprocess.DEVNULL, timeout=15,
        )).digest()
        for rota, nome in ARQUIVOS.items()
    }


def auditar(get=obter, dist=RAIZ / "frontend" / "dist", *, exigir_igualdade=False,
            exigir_ancora=False, referencia: dict[str, bytes] | None = None, esperar=time.sleep) -> tuple[int, list[str]]:
    linhas = ["## Verificação da demo pública (GET)", "",
              "Somente leitura; nenhuma sessão, documento ou transação foi criado."]
    try:
        inicio = time.monotonic()
        for tentativa in range(3):
            try:
                saude = json.loads(get("/api/saude", 100_000))
                if not isinstance(saude, dict) or set(saude) != {"ok"} or saude["ok"] is not True:
                    raise ValueError("Formato de saúde inesperado.")
                break
            except (OSError, ValueError):
                linhas.append(f"Saúde: tentativa {tentativa + 1}/3 sem sucesso.")
                if tentativa == 2:
                    raise
                esperar(5)
        linhas.append(f"Saúde: OK em {time.monotonic() - inicio:.1f}s (inclui inicialização a frio).")
        if referencia is not None and set(referencia) != set(ARQUIVOS):
            raise ValueError("Referência estática incompleta.")
        linhas += ["", "| Recurso | Igual à candidata? |" + (" Igual à referência publicada? |" if referencia is not None else ""),
                   "|---|---|" + ("---|" if referencia is not None else "")]
        divergentes = []
        divergentes_referencia = []
        for rota, nome in ARQUIVOS.items():
            remoto = hashlib.sha256(get(rota)).digest()
            local = hashlib.sha256((dist / nome).read_bytes()).digest()
            igual = remoto == local
            mesma_referencia = referencia is not None and remoto == referencia[rota]
            linhas.append(f"| {rota} | {'Sim' if igual else 'Não'} |" +
                          (f" {'Sim' if mesma_referencia else 'Não'} |" if referencia is not None else ""))
            if referencia is not None and not mesma_referencia:
                divergentes_referencia.append(rota)
            if not igual:
                divergentes.append(rota)
        if divergentes:
            linhas.append("A demo não está servindo os mesmos arquivos desta revisão. Não foi feito deploy.")
        else:
            linhas.append("Os três arquivos públicos coincidem; isso não prova identidade do backend.")
        if referencia is not None:
            linhas.append("Referência publicada: " + ("divergente; confira a revisão em produção." if divergentes_referencia else "os três arquivos coincidem."))
        esquema = json.loads(get("/openapi.json"))
        if not isinstance(esquema, dict) or not isinstance(esquema.get("paths"), dict):
            raise ValueError("OpenAPI inválido.")
        for rota in ROTAS:
            operacoes = esquema["paths"].get(rota)
            if not isinstance(operacoes, dict) or "get" not in operacoes:
                raise ValueError("OpenAPI não declara as consultas públicas esperadas.")
        linhas.append("OpenAPI: consultas públicas declaradas.")
        ancora = validar_ancora(json.loads(get("/api/publico/ancora", 100_000)))
        linhas += ["", "Âncora Sepolia declarada: " + ("configurada" if ancora["configurada"] else "não configurada"),
                   "Automática: " + ("configurada" if ancora["automatica_configurada"] else "não configurada"),
                   "Contrato declarado: " + (ancora["contrato_configurado"] or "nenhum")]
        linhas.append("A consulta não comprova conectividade RPC, implantação de bytecode nem confirmação de transação.")
        falha = ((exigir_igualdade and bool(divergentes)) or bool(divergentes_referencia)
                 or (exigir_ancora and not ancora["configurada"]))
        return int(falha), linhas
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as erro:
        # Não mostrar corpos, valores inesperados, cabeçalhos ou URLs vindos da resposta.
        linhas.append("Verificação incompleta: " + type(erro).__name__ + ".")
        return 1, linhas


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--exigir-igualdade", action="store_true", help="Falha se o HTML/JS/CSS diferirem da revisão.")
    p.add_argument("--exigir-ancora", action="store_true", help="Falha se a âncora não estiver declarada como configurada.")
    p.add_argument("--referencia-publicada", metavar="SHA", help="Exige igualdade dos três arquivos públicos com este commit local, independentemente da candidata.")
    p.add_argument("--resumo", type=Path, help="Arquivo Markdown opcional de resumo.")
    args = p.parse_args()
    try:
        referencia = hashes_referencia(args.referencia_publicada) if args.referencia_publicada else None
    except (ValueError, OSError, subprocess.SubprocessError):
        p.error("Não foi possível ler a revisão de referência; busque seu histórico Git.")
    codigo, linhas = auditar(exigir_igualdade=args.exigir_igualdade, exigir_ancora=args.exigir_ancora, referencia=referencia)
    if args.referencia_publicada:
        linhas.insert(2, "Commit de referência: " + args.referencia_publicada)
    resumo = "\n".join(linhas) + "\n"
    print(resumo)
    if args.resumo:
        with args.resumo.open("a", encoding="utf-8") as saida:
            saida.write(resumo)
    return codigo


if __name__ == "__main__":
    sys.exit(main())
