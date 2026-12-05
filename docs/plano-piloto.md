# Plano de piloto institucional e critérios de impacto

Proposta de avaliação futura, preparada após o encerramento da submissão do Hacklab Glina. Não há piloto contratado, usuários externos medidos, estimativa de receita validada nem promessa de implantação. Não use dados reais nesta demonstração.

## Problema e proposta de valor

O usuário que não sabe que foi indicado precisa ser localizado de forma discreta e compreender quais condições faltam para receber um ativo. A instituição precisa evitar transferências indevidas, aplicar a combinação da regra vigente, manter registros verificáveis e justificar decisões.

O Meu Cartório propõe um fluxo institucional B2B: operadores de uma estrutura de investimentos usam um motor explicável de sucessão, com interface para custódia/tokenização e revisão humana quando a regra exige. O beneficiário usa o portal; o titular registra sua intenção em vida. O produto não substituiria o cartório, a análise jurídica, a verificação oficial de identidade ou o custodiante.

## Demonstração de valor com números fictícios verificáveis

| Situação | O que a demo evidencia |
|---|---|
| Sofia Almeida | Quinhão simulado de 3.000 cotas, referência de US$ 30.000. Bruma impede recebimento direto; a comparação das alternativas oferece resgate ou venda elegível, com parecer e regras aplicáveis. |
| Venda simulada de Sofia | Proposta de US$ 9,75 por cota: US$ 29.250 brutos, US$ 292,50 de spread e US$ 10 de tarifa, total de US$ 28.947,50 líquidos. Os valores não são retorno de investimento real. |
| Luca Moretti | Adolescente de 16 anos com quinhão de 1.400 cotas no cenário: custódia, sem venda ou resgate direto. O cenário evidencia um bloqueio de segurança, não uma falha de conversão. |
| Controles | Jornadas reproduzíveis exemplificam recusa a documentos insuficientes, carteira não aprovada, eventos contestados e trilha adulterada. Testes automatizados não medem, por si só, benefício econômico. |

As quantias e restrições são as dos cenários fictícios e dos testes do repositório; não extrapole para clientes reais. O mercado web é um simulador local de cotas; os contratos de referência são demonstrados separadamente em Sepolia.

## Piloto proposto, sem dados reais

| Fase | Objetivo e critério de avanço |
|---|---|
| 1 — Descoberta | Entrevistar operadores e responsáveis por compliance, mapear etapas, documentos, regras reais e responsabilidades. Não coletar documentos. |
| 2 — Teste de fluxo fictício | Usar cenários representativos e participantes que não desenvolveram o produto. Comparar tarefas com um fluxo manual de referência, sem alterar um sistema institucional. |
| 3 — Avaliação técnica | Revisar modelo de ameaças, autorização, privacidade, recuperação, persistência, trilha e interface de custódia; somente ambiente isolado. |
| 4 — Decisão institucional | Apresentar métricas e incidentes; decidir se cabe a uma instituição financiar integração real, sob revisão jurídica e de governança. Não migrar dados automaticamente. |

## Métricas de sucesso a medir (sem valores inventados)

- **Taxa de conclusão sem ajuda:** tarefas corretamente concluídas / tarefas tentadas; medir por tipo de pessoa e cenário.
- **Tempo até a próxima ação correta:** mediana, dispersão e casos de desistência; separar esperas legais de tempo operacional.
- **Retrabalho:** solicitações de informação ou documento repetidas por caso; comparar cenário equivalente.
- **Compreensão das recusas:** proporção de participantes que conseguem explicar o bloqueio e a próxima ação possível.
- **Integridade e segurança:** nenhuma transferência simulada contra uma condição obrigatória; qualquer violação bloqueia o avanço do piloto.
- **Esforço de integração:** horas e mudanças necessárias para configurar uma jurisdição de teste e ligar uma implementação de custódia de referência.

Registrar tamanho da amostra, papéis, versão, limitações e consentimento. Reportar separadamente métricas de UX, processo operacional e testes automatizados. Não publicar dados pessoais, identificadores de sessão, documentos ou segredos.

## Condições para uma versão institucional

Autenticação e identidade reais; autorização e segregação de funções; regras jurídicas validadas e versionadas; armazenamento durável, backups e recuperação; integração autorizada com custódia e pagamentos; monitoramento; revisão de privacidade e segurança; governança de alterações. A conta local, a biometria simulada e as jurisdições fictícias do MVP não atendem a esses requisitos.

Uma hipótese de modelo de negócio seria licença ou integração institucional, não cobrança de um beneficiário vulnerável por acesso ao procedimento. A forma contratual, custos, disposição a pagar e responsabilidades precisam de validação com instituições. Não há previsão financeira validada.
