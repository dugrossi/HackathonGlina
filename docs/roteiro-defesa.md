# Roteiro de defesa — Meu Cartório

Material de preparação da apresentação oral, elaborado em 05/12/2026 após o prazo de submissão. Não representa uma nova entrega; só deve ser usado na etapa de defesa se as regras do evento permitirem.

## Mensagem principal

Uma família pode perder acesso a um investimento internacional porque os herdeiros desconhecem sua existência. Ao mesmo tempo, um sistema não pode transferir patrimônio apenas porque alguém apresentou um documento ou porque o titular ficou inativo.

O Meu Cartório conecta a intenção do titular à execução sucessória, respeitando as regras do cenário e deixando explícito o que precisa de revisão humana. A instituição obtém uma trilha verificável; o herdeiro entende o motivo de cada decisão.

## Roteiro oral de até 3 minutos

| Tempo | Mostrar | Mensagem |
|---|---|---|
| 0:00–0:25 | Página inicial | Sofia não sabe que foi indicada. O portal tem a área de conta e um sandbox independente para a avaliação. |
| 0:25–0:55 | Aviso e parecer de Sofia | O aviso é discreto; a identidade vem antes da exposição do quinhão. O motor compara as regras e explica documentos e bloqueios. |
| 0:55–1:20 | Moretti e regras | Mostre a proteção dos menores e as exigências de revisão humana e contestação. Compare A/B e mostre o cadastro da regra declarativa de Cora, se o tempo permitir. |
| 1:20–1:50 | Saída e mercado | Portabilidade, resgate e venda no mercado secundário respeitam elegibilidade e limites. O D-9 tem interface para cotas permissionadas; a movimentação na demo web é simulada. |
| 1:50–2:20 | Auditoria | Mostre o hash, o recibo de testnet se estiver disponível e a recusa ao detectar adulteração. A blockchain prova o registro de um hash, não a validade jurídica de uma sucessão. |
| 2:20–2:45 | Evidências de CI | Informe os resultados abaixo. Não some verificações de naturezas diferentes como se fossem uma única métrica. |
| 2:45–3:00 | Fechamento | A regra de negócio determina o que pode ser automatizado; a revisão humana resolve o que precisa de análise; a auditoria conecta as duas decisões. |

## Evidências já registradas no repositório oficial

Resultados do CI oficial no commit `4429550fa8f285fcbd23a03dfb31504871501fa5`, iniciado em 04/12/2026 (horário de Brasília):

- [API, contratos, frontend e navegador](https://github.com/dugrossi/HackathonGlina/actions/runs/47469266518): quatro jobs aprovados; 705 verificações do testador da API, 85 testes Foundry, 58 passos nas três jornadas Chromium.
- [Relatório do navegador](https://github.com/dugrossi/HackathonGlina/actions/runs/47469266518/artifacts/15910797030): 27 telas auditadas, zero violações sérias/críticas e zero telas com transbordamento horizontal nos cenários testados. Isso não constitui certificação integral de acessibilidade.
- [Compatibilidade](https://github.com/dugrossi/HackathonGlina/actions/runs/47469266554): sucesso.
- [Verificação pública somente GET](https://github.com/dugrossi/HackathonGlina/actions/runs/47469266544): saúde e correspondência do HTML, JavaScript e CSS públicos com a revisão à época; não certifica identidade do backend ou disponibilidade futura.
- [Implantação dos cinco contratos](https://github.com/dugrossi/HackathonGlina/actions/runs/47426666663): evidência de implantação e ancoragem sintética em Sepolia. [Relatório completo](implantacao-sepolia.md).

## Preparação antes de demonstrar

1. Abra o [pitch](https://youtu.be/rgT-EFvOS4c), a [demo pública](https://cartorio-digital-p2f1.onrender.com/) e os links de CI.
2. A consulta de [saúde](https://cartorio-digital-p2f1.onrender.com/api/saude) pode levar até 90 segundos em inicialização a frio. Faça o aquecimento antes da apresentação, se permitido.
3. Consulte o [estado da configuração da âncora](https://cartorio-digital-p2f1.onrender.com/api/publico/ancora) sem abrir um sandbox. Não trate `configurada: true` como prova da confirmação de uma transação.
4. Verifique qual endereço está realmente configurado. O relatório de implantação distingue o contrato do job e o contrato informado para a jornada Sofia. A consulta GET de 05/12 confirmou o endereço de configuração informado para Sofia; o hash completo da transação não foi conferido independentemente. Use o recibo completo correspondente, sem misturá-los.
5. Se a rede de teste estiver indisponível, mostre o modo local e a evidência arquivada; não alegue que uma transação foi enviada ou confirmada.
6. Tenha o vídeo e as evidências existentes disponíveis como contingência. Nunca envie documento ou dado pessoal real, chave privada ou token de sessão.

## Validação com pessoas — protocolo opcional para pesquisa posterior

Não há resultados de usuários externos registrados neste roteiro. Para uma avaliação futura autorizada, convide pessoas que não participaram do desenvolvimento e forneça apenas dados fictícios. Peça que encontrem o sandbox, identifiquem o que fazer após um aviso de sucessão, expliquem por que um caso de menor fica bloqueado e localizem a prova disponível. Meça tempo, erros, conclusão e compreensão, com consentimento. Não publique dados identificáveis, nem extrapole uma amostra pequena.

## Limites de viabilidade

A versão é educacional, não um cartório oficial nem uma aplicação de custódia. Em produção ainda seriam necessários autenticação real e identidade verificada, processo jurídico aplicável, armazenamento durável, integração com sistemas institucionais e análise de segurança e privacidade. A conta da demo fica no navegador e não equivale a login de produção. O benefício de negócio é a possibilidade de reduzir retrabalho e incerteza; não há medida empírica de economia validada.

## Verificação pública reproduzível

Execute, a partir da raiz, `python scripts/verificar_demo_publica.py --exigir-ancora` (Python 3.10+; sem dependências externas). O script faz somente GET, verifica o formato público da configuração Sepolia, compara os arquivos estáticos por SHA-256 e relata explicitamente divergências. Use `--exigir-igualdade` somente quando a revisão deveria estar publicada. A candidata pós-submissão não deve ser considerada publicada se os arquivos divergirem. O comando não cria sessões, não faz transações e não comprova confirmação na rede.

Na fork, o workflow também usa `--referencia-publicada 4429550fa8f285fcbd23a03dfb31504871501fa5`, com histórico Git disponível, para exigir igualdade dos três arquivos estáticos com a revisão oficial homologada. Uma divergência nessa comparação indica mudança do conteúdo público e merece nova conferência; não identifica por si só outro commit, nem a versão do backend.

Para a banca que perguntar sobre adoção e impacto, consulte o [plano de piloto institucional](plano-piloto.md). Use os números fictícios de Sofia e Luca apenas para explicar a decisão do motor, nunca como demonstração de economia real ou retorno financeiro.
