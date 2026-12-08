# Modelo de segurança e segurança operacional

## Regras obrigatórias antes de habilitar experimentos

- Usar compartment exclusivo para laboratório.
- Permitir somente OCIDs cadastrados e aprovados.
- Usar IAM de privilégio mínimo.
- Separar identidade do Control Plane e do agente.
- Exigir aprovação para ações disruptivas.
- Definir duração máxima e limites por experimento.
- Implementar cancelamento e recuperação.
- Registrar ator, alvo, parâmetros, timestamps e resultado.
- Bloquear experimentos concorrentes sobre o mesmo alvo.
- Validar conectividade e saúde antes e depois.

## Princípio de falha segura

Se não for possível validar autorização, alvo, pré-condições ou mecanismo de recuperação, o experimento não deve começar.

O agente não deve executar comandos arbitrários recebidos da API. Cada tipo de experimento deve ter implementação própria, parâmetros tipados e limites rígidos.
