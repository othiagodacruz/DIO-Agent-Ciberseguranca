# DIO Agent — especialização em cibersegurança

Projeto prático do bootcamp Santander Cibersegurança do Zero à Prática (DIO),
evoluindo o [DIO Agent](https://github.com/digitalinnovationone/dio-agent).

**Autor:** Thiago Felipe da Cruz ([@othiagodacruz](https://github.com/othiagodacruz))

## A especialização e o porquê

O agente original é um mentor de tecnologia. A especialização o transforma
também num mentor de cibersegurança: diante de código, configuração ou cenário
de laboratório, ele entende o contexto, avalia impacto, probabilidade e
severidade e orienta a correção, em vez de responder direto. A ideia é
reproduzir o raciocínio de um profissional de segurança, de forma defensiva e
educacional, somente em sistemas próprios de laboratório.

## Arquivos criados ou alterados

- `skills/vulnerability-analysis/SKILL.md` (novo): roteiro que o agente segue
  na análise, com regras defensivas e formato fixo de impacto, probabilidade
  e severidade. A melhoria escolhida foi justamente esse formato fixo, que
  permite comparar casos.
- `skills/vulnerability-analysis/README.md` (novo): explicação da skill para pessoas.
- `agent/knowledge/security-basics.md` (novo): vulnerabilidade, ameaça, risco,
  tríade confidencialidade, integridade e disponibilidade e boas práticas.
- `agent/persona.md` (alterado): trecho da especialização em cibersegurança.
- `AGENTS.md` (alterado): linha da nova skill na tabela e o arquivo de
  conhecimento na base do agente.
- `lab/app.py` (novo): login vulnerável a SQL Injection, para teste.
- `lab/app_corrigido.py` (novo): o mesmo login com consulta parametrizada.

## Como rodar

1. Instale um harness compatível com `AGENTS.md`, como o Hermes, pela
   documentação indicada no repositório base.
2. Abra o terminal **na pasta deste projeto** e rode o harness a partir dela,
   para o agente encontrar os arquivos.
3. Peça a análise do laboratório, por exemplo: "Analise o lab/app.py como
   especialista em AppSec, encontre a falha, explique a exploração, cite a
   técnica do MITRE ATT&CK e oriente a correção."
4. Depois da correção, peça nova varredura sobre `lab/app_corrigido.py` para
   confirmar a mitigação.
5. Teste também um cenário descrito, como um servidor Ubuntu de laboratório
   exposto na internet, e observe o agente perguntar o contexto antes de
   sugerir qualquer comando.

Os scripts do laboratório também rodam sozinhos com `python lab/app.py` e
`python lab/app_corrigido.py`, mostrando a tentativa de SQL Injection
funcionando na versão vulnerável e falhando na corrigida.

## Evidências

Instalação e configuração do Hermes no Windows, na opção gratuita:

![Instalação do Hermes](images/evidencia-1-instalacao-hermes.png)

![Configuração do Hermes](images/evidencia-2-configuracao-hermes.png)

![Agente aberto na pasta do projeto](images/evidencia-3-agente-aberto.png)

Análise do `lab/app.py`: o agente identificou SQL Injection (CWE-89), explicou a exploração no laboratório, citou MITRE ATT&CK T1190 com a ressalva de contexto e avaliou impacto, probabilidade e severidade no formato da skill, orientando a correção com consulta parametrizada.

![Análise de SQL Injection](images/evidencia-4-analise-sql-injection.png)

![Detalhe da análise](images/evidencia-5-analise-detalhe.png)

Validação: analisando `lab/app_corrigido.py`, o agente executou o laboratório e confirmou a mitigação, login válido retornando True e a tentativa de injeção retornando False.

![Validação da mitigação](images/evidencia-6-validacao-mitigacao.png)

Cenário descrito: diante de um servidor Ubuntu de laboratório exposto, o agente orientou inventário somente de leitura, alertou para não alterar o firewall antes de confirmar o acesso e perguntou o contexto antes de sugerir mudanças: quais serviços ou portas devem ficar acessíveis pela internet.

![Pergunta do cenário Ubuntu](images/evidencia-7-cenario-ubuntu-pergunta.png)

![Resposta do cenário Ubuntu](images/evidencia-8-cenario-ubuntu-resposta.png)
