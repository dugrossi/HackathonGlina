# Implantação em Sepolia — Meu Cartório

### Consulta pública — 05/12/2026, 06h15 (Brasília)

A [verificação GET da candidata na fork](https://github.com/westery00/HackathonGlina-davi/actions/runs/47503207072) confirmou que o servidor público declarou a rede Sepolia (chain ID esperado 11155111), a âncora e a ancoragem automática como configuradas, com o endereço [0xD7AE3941CE23Fa4D24aada6Be6d79f9546c89693](https://sepolia.etherscan.io/address/0xD7AE3941CE23Fa4D24aada6Be6d79f9546c89693). A saúde respondeu em 27,2 s, incluindo eventual inicialização a frio. O HTML, JS e CSS públicos eram diferentes dos da candidata pós-submissão, como esperado: nenhum deploy dessa candidata foi realizado.

A consulta não executou jornadas, não enviou dados, não consultou o RPC e não comprova por si só a confirmação de uma transação. Não foi possível consultar diretamente o explorador para identificar o hash completo da jornada Sofia; o bloco relatado permanece uma referência a conferir. O contrato declarado confirma o endereço de configuração informado pela equipe, não o endereço do job de implantação de 04/12.

### Implantação confirmada pelo GitHub Actions — 04/12/2026

A [execução 47426666663](https://github.com/dugrossi/HackathonGlina/actions/runs/47426666663), no commit `350ad4b9f1e3484170ad1ca75cbd8b742c34cb52`, concluiu com sucesso as etapas de validação (85 testes Foundry), implantação em Sepolia e publicação de evidências. O relatório do job registra estes endereços e recibos públicos:

| Contrato | Endereço | Criação |
|---|---|---|
| AncoraAuditoria | [0xbB66443cb7E454d2266780bCc74daD95cd3F2782](https://sepolia.etherscan.io/address/0xbB66443cb7E454d2266780bCc74daD95cd3F2782) | [Recibo](https://sepolia.etherscan.io/tx/0x7728c127c5fdbbf9e170c452f4888b61fefa3051530243a0f2930cc5f21bf1e2) |
| RegistroCarteiras | [0x345A78509c5D901cb215eDA121Fc115Dcc2c66c4](https://sepolia.etherscan.io/address/0x345A78509c5D901cb215eDA121Fc115Dcc2c66c4) | [Recibo](https://sepolia.etherscan.io/tx/0x6bb89f4eaf88e311db0ce0a8b8271899792f1871cb3be72cac0193090afebd1d) |
| CotaLina | [0x099616B7BD60858fcB3AdD15B74d4486511Cc2F8](https://sepolia.etherscan.io/address/0x099616B7BD60858fcB3AdD15B74d4486511Cc2F8) | [Recibo](https://sepolia.etherscan.io/tx/0x4e31b999e9f62f46bbd4bf2fa597d8a18f2416b005d375241cb5aa5f6ce941dc) |
| DolarTeste | [0x5E0e01Aeb18fb52d88Cf66Dbb05dD17a4Fca095D](https://sepolia.etherscan.io/address/0x5E0e01Aeb18fb52d88Cf66Dbb05dD17a4Fca095D) | [Recibo](https://sepolia.etherscan.io/tx/0x5158ae9c3e92db319fbf0e0f5671bf80dcb0aa65dfc8cd2144972eac742e3122) |
| MercadoSecundario | [0xf2D6F4D9A69818E28Fb80bBdc4616994595ff366](https://sepolia.etherscan.io/address/0xf2D6F4D9A69818E28Fb80bBdc4616994595ff366) | [Recibo](https://sepolia.etherscan.io/tx/0x11e425bc6c1dfee8ee98ffe71a35a5855a411b65fcbc8a2d3dba5e81c23ff42a) |

- [Recibo da ancoragem sintética confirmada no relatório](https://sepolia.etherscan.io/tx/0x2a426cd181f28a637b90b0d56576392863c60c49b35f979458d987fb33b04af8). Não corresponde à trilha da jornada Sofia.
- [Configuração pública da demo](https://cartorio-digital-p2f1.onrender.com/api/publico/ancora). A equipe informou outro endereço de âncora para a demo: [0xD7AE3941CE23Fa4D24aada6Be6d79f9546c89693](https://sepolia.etherscan.io/address/0xD7AE3941CE23Fa4D24aada6Be6d79f9546c89693), com ancoragem relatada no [bloco 12271851](https://sepolia.etherscan.io/block/12271851). Não confundir os dois endereços; o endereço de configuração foi conferido por GET em 05/12 (acima); o hash completo da transação da Sofia ainda precisa de conferência independente.

Os registros da execução comprovam o sucesso do workflow, não uma verificação independente deste documento no explorador. A implantação dos contratos não comprova a jornada completa de operações do mercado secundário na rede; o portal continua usando o espelho didático local. Não há prova de reservas do D-9.

### Verificação de 3 de dezembro de 2026 (horário de São Paulo)

Os históricos do workflow na equipe e na fork indicavam zero execuções. Na consulta feita com um sandbox da demo pública, a API retornou `ativa: false`, `contrato: null` e as três variáveis de configuração ausentes. Nenhum endereço ou recibo público foi identificado nessa verificação.

Para conferir a configuração atual desta versão pelo navegador, abra [a consulta pública do Render](https://cartorio-digital-p2f1.onrender.com/api/publico/ancora). A consulta lê a configuração local. Para comprovar o deploy na Sepolia (chain ID 11155111), compare o endereço declarado com o do relatório e confira a transação no Etherscan. Uma resposta 404 indica que a rota ainda não está disponível naquela instância.

### Implantação e conferência

1. Crie uma carteira exclusiva de teste e obtenha ETH de Sepolia em um faucet. Não use uma carteira de patrimônio real.
2. Na fork ou repositório oficial, em Settings → Secrets and variables → Actions, crie os secrets `SEPOLIA_RPC_URL` (endpoint RPC Sepolia) e `ANCORA_PRIVATE_KEY` (chave privada da carteira de teste). Nunca envie a chave por chat, commit ou issue.
3. Após integrar este roteiro à main, abra Actions → Implantar contratos Sepolia → Run workflow, escolha main e informe SEPOLIA. O workflow roda os testes Foundry antes de publicar.
4. Abra o resumo da execução bem-sucedida para ver os endereços e links do Etherscan no navegador. Para guardar uma cópia, baixe o artefato `sepolia-implantacao` da execução. Ele lista os cinco endereços, as transações confirmadas e a ancoragem sintética. Confira que a execução terminou com sucesso; um relatório parcial não comprova a implantação completa.
5. Copie o link permanente da execução bem-sucedida para o README. Para habilitar a âncora da API no Render, configure `SEPOLIA_RPC_URL`, `ANCORA_PRIVATE_KEY` (a mesma carteira) e `ANCORA_CONTRATO` (endereço real de AncoraAuditoria, que aparece no relatório como `ANCORA_CONTRATO`) em Environment. O Render reinicia sozinho. Confira:
   - `GET /api/auditoria/ancora` com qualquer sandbox: `"ativa": true` e `"automatica": {"ligada": true, ...}`. Na tela de Auditoria, o cartão "Âncora pública" passa para "Configurada" e o botão "Ancorar hash agora" é liberado. O front não muda.
   - Rode uma jornada no tour (a da Sofia executa o quinhão no passo 23). Uns 15 a 30 segundos depois, a trilha mostra "Transação de ancoragem registrada", e `GET /api/auditoria/ancora` traz a ancoragem com o link do Etherscan. No Etherscan, o evento `Ancorado` mostra o mesmo hash e o rótulo `sb-…` do sandbox (o id do sandbox nunca vai para a rede).
   - Se nada aparecer, `automatica.ultima_falha` diz o motivo (nó fora do ar, saldo de ETH de teste, teto por hora atingido).
   A demo web continua espelhando o mercado localmente: só a trilha é ancorada.
6. Para a jornada completa do mercado em rede de teste, use o roteiro existente `contracts/demo/demo-rede-de-teste.sh` (ele cria outros contratos e executa operações aprovadas e bloqueadas). O deploy acima não comprova essa jornada completa.

**Validação local (03/12/2026):** este roteiro e a API foram executados contra uma rede local com o mesmo chainId da Sepolia (anvil `--chain-id 11155111`): os cinco contratos e as seis transações de configuração foram confirmados; com a API ligada nessa rede, as jornadas da Sofia e dos Moretti ancoraram a trilha sozinhas (hash na rede igual ao da trilha, transação confirmada, rótulo no lugar do id do sandbox), o botão manual também ancorou, as três jornadas do teste de navegador passaram sem erro e, com a rede desligada, a jornada inteira continuou funcionando. Isso não substitui a publicação na Sepolia, que gera os links públicos.

Alternativa local, com Foundry e jq instalados: configure as duas variáveis de ambiente em terminal seguro e execute `bash contracts/demo/implantar-sepolia.sh`. O relatório fica em `contracts/demo/sepolia-implantacao.md`. Não repita o deploy sem conferir o relatório e o saldo: cada execução bem-sucedida ou parcial pode consumir gás de teste.

### Recuperação da fila e comprovação pública

A execução do quinhão e a tarefa de ancoragem são gravadas na mesma transação SQLite. Os processos do servidor devem compartilhar o mesmo arquivo definido em `DATABASE_URL`. Para sobreviver à substituição do contêiner, esse arquivo precisa estar em um volume persistente. O blueprint de demonstração não provisiona esse volume.

A API busca tarefas ao iniciar e volta a consultar a fila após cada ciclo. Uma tarefa interrompida volta a ficar disponível após o prazo de reserva. Antes do envio automático, o servidor guarda a transação assinada e seu hash. Uma tentativa posterior pode consultar o recibo ou retransmitir os mesmos bytes. A reconciliação também verifica registros pendentes gerados por versões anteriores e pela rota manual. O resultado é anexado à trilha e aparece na tela de auditoria ao atualizar as verificações.

Na apresentação, confira o recibo no explorador, a rede Sepolia, o endereço do contrato e o evento emitido com o hash correspondente ao trecho da trilha. A inclusão no bloco documenta a ancoragem daquele trecho. A portabilidade e o resgate da demonstração web são registrados no sistema do cartório.
