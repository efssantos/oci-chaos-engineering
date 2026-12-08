# OCI Integration

A integração OCI ainda não executa operações. A próxima etapa deverá começar com autenticação e descoberta **somente leitura** de Compute Instances.

Diretrizes:
- Preferir Instance Principals / Resource Principals quando o workload estiver hospedado na OCI e a configuração suportar esse fluxo.
- Para desenvolvimento local, usar OCI CLI/configuração local fora do repositório.
- Nunca armazenar chaves privadas ou tokens no código, imagem Docker ou Git.
- Restringir políticas IAM ao compartment de laboratório.
