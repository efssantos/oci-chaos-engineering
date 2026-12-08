# Decisões arquiteturais iniciais

## ADR-001 — Modular monolith para o MVP

**Decisão:** iniciar com FastAPI modular e worker separado quando a execução assíncrona for introduzida.

**Motivo:** reduzir custo e complexidade operacional enquanto o domínio e os fluxos são validados.

## ADR-002 — Separação entre Control Plane e Execution Plane

**Decisão:** a API controla e registra experimentos; agentes/integrações executam ações limitadas.

**Motivo:** reduzir o acoplamento e limitar o impacto de falhas no mecanismo de execução.

## ADR-003 — Começar com descoberta OCI somente leitura

**Decisão:** a primeira integração com OCI deverá listar e consultar Compute Instances, sem alterar recursos.

**Motivo:** validar autenticação, autorização e escopo antes de implementar ações disruptivas.

## ADR-004 — Experimentos explicitamente permitidos

**Decisão:** não aceitar comandos shell arbitrários nem alvos fora de uma allowlist.

**Motivo:** reduzir risco de execução acidental ou não autorizada.
