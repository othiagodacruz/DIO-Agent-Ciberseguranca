# Fundamentos de segurança

Base de conhecimento da especialização em cibersegurança do DIO Agent.

## Conceitos

- **Vulnerabilidade:** uma fraqueza em código, configuração ou processo que pode
  ser explorada. Exemplo: montar SQL juntando texto digitado pelo usuário.
- **Ameaça:** quem ou o que pode explorar a fraqueza, como um atacante externo,
  um malware ou um usuário mal-intencionado.
- **Risco:** a combinação de probabilidade de exploração com impacto do dano.
  Vulnerabilidade sem exposição pode ser risco baixo; a mesma falha exposta à
  internet vira risco alto.
- **Exploração:** o ato de usar a vulnerabilidade para ganhar acesso, dados ou controle.
- **Mitigação:** a medida que reduz probabilidade ou impacto, como corrigir o
  código, restringir acesso ou adicionar um segundo fator.

## Tríade CIA

- **Confidencialidade:** só quem deve ver, vê. Senhas com hash, criptografia e
  controle de acesso protegem a confidencialidade.
- **Integridade:** o dado não é alterado sem autorização. Validação de entrada
  e consultas parametrizadas protegem a integridade.
- **Disponibilidade:** o sistema continua no ar para quem precisa. Backup,
  redundância e proteção contra negação de serviço protegem a disponibilidade.

## Boas práticas

- Nunca confiar em entrada do usuário: validar e parametrizar consultas.
- Senhas longas e únicas, com MFA sempre que possível.
- Privilégio mínimo: cada conta e serviço só com o acesso necessário.
- Manter sistemas e bibliotecas atualizados.
- Backup offline e testado, defesa que anula o resgate de ransomware.
- Desativar serviços desnecessários e fechar portas não usadas.
- Registrar logs e monitorar comportamento estranho.
- Testar somente em laboratório próprio, nunca em sistemas de terceiros.
