# OCI ChaosLab

**OCI ChaosLab é uma plataforma experimental de Chaos Engineering para Oracle Cloud Infrastructure (OCI).** Seu foco é permitir que equipes de infraestrutura e engenharia avaliem, de forma controlada e segura, a resiliência de workloads executados na Oracle Cloud.

A proposta é oferecer um fluxo centralizado para descobrir recursos OCI, selecionar alvos explicitamente autorizados, planejar experimentos de falha, acompanhar seus efeitos e registrar evidências. O projeto prioriza segurança operacional, baixo custo e evolução incremental, incluindo compatibilidade com OCI Free Tier quando houver limites e capacidade disponíveis.

## Foco e objetivos do projeto

O OCI ChaosLab não é uma ferramenta genérica de monitoramento nem um provisionador de infraestrutura. É uma plataforma de experimentação controlada para validar como aplicações e infraestrutura reagem a falhas.

Objetivos principais:

- Descobrir e inventariar recursos de Compute na OCI.
- Permitir o cadastro e a autorização explícita de recursos destinados ao laboratório.
- Disponibilizar um catálogo de experimentos predefinidos, limitados e auditáveis.
- Exigir aprovação do operador antes de qualquer ação disruptiva.
- Aplicar verificações anteriores e posteriores, limites de execução, timeout e condições de interrupção.
- Registrar execução, impacto observado, resultado e evidências para análise de resiliência.
- Evoluir para uma interface única de planejamento, execução supervisionada e consulta dos experimentos.

**Escopo inicial:** Oracle Cloud Infrastructure, com foco em Compute Instances. Outras clouds não fazem parte do escopo atual.

## Estado atual

**Etapa atual:** base local operacional e integração OCI somente leitura para descoberta de Compute Instances.

Já implementado:
- Frontend React + TypeScript.
- Backend FastAPI.
- Base de persistência PostgreSQL.
- Ambiente local com Docker Compose.
- Integração com OCI SDK para consultar Compute.
- Endpoints de status da conexão e listagem de instâncias.

Ainda não implementado:
- Motor de execução de experimentos.
- Agente de execução nas VMs-alvo.
- Cadastro e allowlist de alvos.
- Fluxo de aprovação de experimentos.
- Coleta de métricas, orquestração e relatórios.
- Autenticação e autorização de produção para a API.

A listagem vazia de instâncias é um resultado válido quando o compartimento consultado ainda não possui VMs. A conexão OCI pode estar funcionando mesmo sem recursos para listar.

## Princípios de segurança

- O comportamento padrão é somente leitura.
- Nenhum experimento pode atingir recursos fora de uma allowlist explícita em um compartimento dedicado ao laboratório.
- Ações disruptivas exigirão aprovação explícita, limites rígidos, timeout, verificações de saúde, recuperação e trilha de auditoria.
- É proibida a execução de comandos arbitrários recebidos pela API ou interface.
- Recursos de produção não devem ser usados como alvos.
- Credenciais OCI, arquivos .env e chaves privadas nunca devem ser versionados.
- A integração de inventário também deve ser protegida por autenticação e autorização antes de qualquer exposição pública.

## Arquitetura inicial

- `frontend/`: interface React + TypeScript.
- `backend/`: API FastAPI, configuração, persistência e integração OCI.
- `terraform/`: base para provisionamento OCI.
- `docs/`: decisões arquiteturais e modelo de segurança.
- `AGENTS.md`: orientações de contexto, arquitetura, segurança e desenvolvimento para agentes de IA que contribuam com o repositório.

A arquitetura inicial é um monólito modular. A separação em serviços independentes só deve ser considerada quando houver necessidade técnica comprovada.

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
2. No arquivo `.oci/config`, configure `key_file` para o caminho dentro do container, por exemplo: `/home/app/.oci/oci_api_key.pem`. O nome deve corresponder ao arquivo realmente colocado na pasta.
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

## Roadmap

1. Consolidar a integração OCI somente leitura e a descoberta de recursos.
2. Implementar cadastro de alvos e allowlist por OCID.
3. Definir catálogo versionado de experimentos e contratos de parâmetros.
4. Implementar aprovação, pre-checks, limites, timeout, kill switch, recuperação e auditoria.
5. Desenvolver o agente de execução com operações estritamente predefinidas.
6. Adicionar métricas, orquestração e relatórios de resultados.

## Licença

A definir antes de uma distribuição formal.
