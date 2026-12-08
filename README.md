# OCI ChaosLab

Plataforma experimental de Chaos Engineering para Oracle Cloud Infrastructure (OCI). O objetivo é executar experimentos controlados, observar impactos e produzir evidências sobre a resiliência de workloads em OCI.

## Estado atual

**Foundation / Etapa 1:** estrutura inicial com FastAPI, React, PostgreSQL e Docker Compose. A integração OCI e a execução de experimentos ainda não estão habilitadas.

## Arquitetura inicial

- `frontend/`: interface React + TypeScript.
- `backend/`: API FastAPI, configuração, persistência e futuros módulos de experimento.
- `terraform/`: base para provisionamento OCI.
- `docs/`: decisões arquiteturais e modelo de segurança.

## Pré-requisitos

- Docker Engine e Docker Compose v2
- Git
- Opcional: Node.js 20+ e Python 3.12+ para desenvolvimento fora dos containers

## Executar localmente

1. Copie `.env.example` para `.env`.
2. Altere `POSTGRES_PASSWORD` e mantenha o mesmo valor em `DATABASE_URL`.
3. Execute:

```bash
docker compose up --build -d
```

Endpoints locais:
- API: http://localhost:8000
- Documentação OpenAPI: http://localhost:8000/docs
- Frontend: http://localhost:5173
- Health check: http://localhost:8000/api/v1/health

Para acompanhar os logs: `docker compose logs -f backend frontend db`.
Para encerrar: `docker compose down`.
Para apagar também os dados locais do PostgreSQL: `docker compose down -v`.

## Segurança

- Não versione chaves OCI, credenciais ou arquivos de configuração.
- O `.env` é ignorado pelo Git; mantenha `.env.example` sem segredos.
- Não conecte o MVP a workloads de produção.
- Antes de habilitar execução, implemente allowlist de recursos, aprovação explícita, limites, timeout, auditoria, recuperação e mecanismo de interrupção.
- Nenhum endpoint de injeção de falhas está implementado nesta etapa.

## Próximas etapas

1. Integração OCI somente leitura para descoberta de Compute Instances.
2. Cadastro de recursos autorizados.
3. Agente de laboratório com experimentos limitados.
4. Orquestração, métricas e relatórios.

## Licença

A definir antes de uma distribuição formal.
