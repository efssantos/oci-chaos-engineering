# OCI ChaosLab

Plataforma experimental de Chaos Engineering para Oracle Cloud Infrastructure (OCI). O objetivo é executar experimentos controlados, observar impactos e produzir evidências sobre a resiliência de workloads em OCI.

## Estado atual

**Etapa 2:** estrutura local com FastAPI, React, PostgreSQL e Docker Compose, além da primeira integração OCI somente leitura para descoberta de Compute Instances. A execução de experimentos ainda não está habilitada.

## Arquitetura inicial

- `frontend/`: interface React + TypeScript.
- `backend/`: API FastAPI, configuração, persistência e integração OCI.
- `terraform/`: base para provisionamento OCI.
- `docs/`: decisões arquiteturais e modelo de segurança.

## Pré-requisitos

- Docker Engine e Docker Compose v2
- Git
- Uma tenancy OCI com API Key configurada para um usuário IAM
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

## Conectar à OCI (somente leitura)

1. Crie a pasta local `.oci/` na raiz do projeto e coloque nela o arquivo `config` e a chave privada da API Key.
2. No arquivo `.oci/config`, configure `key_file` para o caminho dentro do container: `/home/app/.oci/oci_api_key.pem`.
3. No `.env`, configure:
   - `OCI_CONFIG_FILE=/home/app/.oci/config`
   - `OCI_PROFILE=DEFAULT`
   - `OCI_COMPARTMENT_ID=<OCID do compartment de laboratório>`
   - `OCI_REGION=` para usar a região definida no perfil OCI, ou informe uma região explicitamente.
4. Crie um grupo IAM dedicado, adicione o usuário da API Key e conceda somente:
   
   ```text
   Allow group <nome_do_grupo> to inspect instances in compartment <nome_do_compartment>
   ```

5. Recrie os serviços para montar as credenciais em modo somente leitura:

```bash
docker compose up --build -d
```

6. Valide em:
   - `GET /api/v1/oci/status`
   - `GET /api/v1/oci/instances`

O Compose monta `.oci/` como somente leitura. A pasta `.oci/` e o arquivo `.env` são ignorados pelo Git. Não compartilhe a chave privada nem a inclua em commits.

## Segurança

- A integração atual consulta somente Compute Instances; não cria, altera, reinicia ou encerra recursos.
- Use um compartment dedicado ao laboratório e não conecte workloads de produção.
- Antes de habilitar execução, implemente allowlist de recursos, aprovação explícita, limites, timeout, auditoria, recuperação e mecanismo de interrupção.
- Nenhum endpoint de injeção de falhas está implementado nesta etapa.

## Próximas etapas

1. Validar autenticação OCI e descoberta de Compute Instances.
2. Cadastro de recursos autorizados.
3. Agente de laboratório com experimentos limitados.
4. Orquestração, métricas e relatórios.

## Licença

A definir antes de uma distribuição formal.
