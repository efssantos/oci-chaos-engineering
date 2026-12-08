# AGENTS.md

## Project identity

OCI ChaosLab is an experimental, safety-first Chaos Engineering platform for Oracle Cloud Infrastructure (OCI). It helps engineers evaluate workload resilience through controlled, bounded, observable experiments against explicitly authorized OCI resources.

The project is OCI-focused. Do not introduce AWS, Azure, or other cloud-provider abstractions unless an explicitly approved requirement changes this scope.

## Product goals

- Discover OCI Compute resources through the OCI SDK.
- Let an operator explicitly register and authorize laboratory targets.
- Run a small catalog of predefined, bounded chaos experiments.
- Capture preconditions, execution events, health signals, outcomes, and audit evidence.
- Provide an interface for planning, approving, observing, and reviewing experiments.
- Keep the initial operating model affordable and compatible with OCI Free Tier where capacity and service limits allow.

## Current implementation status

Treat the repository as the source of truth and verify code before claiming a feature exists.

Currently implemented:
- React + TypeScript frontend.
- FastAPI backend.
- PostgreSQL persistence foundation.
- Docker Compose local environment.
- OCI SDK integration for read-only Compute discovery.
- OCI status and instance-listing API endpoints.

Not yet implemented:
- Experiment execution engine.
- Execution agent on target instances.
- Target allowlist/registration workflow.
- Experiment approval workflow.
- Metrics collection, experiment orchestration, and reports.
- Production-grade API authentication/authorization.

Do not describe planned functionality as implemented. An empty instance list is a valid result when the selected compartment contains no Compute instances.

## Architecture and technology boundaries

- Keep the initial architecture as a modular monolith.
- Frontend: React, TypeScript, and the existing project tooling.
- Backend: Python 3.12, FastAPI, Pydantic Settings, SQLAlchemy, and the OCI Python SDK.
- Database: PostgreSQL.
- Local development: Docker Compose.
- Infrastructure definitions: Terraform, focused on OCI.
- Keep provider-specific code isolated under backend integrations; do not build speculative multi-cloud layers.

Follow existing conventions and dependency versions unless a change is justified. Prefer small, cohesive modules and explicit interfaces over premature abstractions.

## Non-negotiable safety rules

1. Never execute arbitrary shell commands received from the API, UI, user, or cloud.
2. Experiments must come from a predefined, reviewed catalog with strict parameter schemas.
3. Every experiment must target an explicitly allowlisted OCI resource in a dedicated laboratory compartment.
4. Require explicit operator approval before any disruptive action.
5. Enforce bounded resource usage, maximum duration, timeouts, and concurrency limits.
6. Implement pre-checks, abort conditions, post-checks, and a documented recovery path before enabling an experiment.
7. Provide a kill switch and durable audit trail before enabling execution.
8. Never target production resources or infer authorization from discovery results.
9. Default to read-only behavior. Do not add destructive OCI API calls unless the complete safety controls above are implemented and reviewed.
10. Do not silently retry disruptive operations.

Initial experiment candidates, only after the safety controls exist:
- Bounded CPU stress.
- Bounded memory stress.
- Termination of a specifically designated test process.
- OCI reboot of an explicitly allowlisted laboratory VM, with approval and recovery controls.

Stopping or terminating arbitrary instances/processes is out of scope.

## Security and secrets

- Never commit API private keys, OCI config files, .env files, tokens, passwords, or generated credentials.
- Keep .oci/ and .env ignored by Git.
- Mount OCI credentials read-only into containers.
- Never print secret values in logs, test output, exceptions, or documentation.
- Use least-privilege OCI IAM policies and a dedicated laboratory compartment.
- Treat inventory data as sensitive; read-only endpoints still require authentication and authorization before public exposure.
- Do not weaken TLS, authentication, IAM, container hardening, or validation to make a test pass.
- If a credential is exposed, stop using it, revoke it in OCI, and follow a deliberate repository-history cleanup process. Deleting a secret in a later commit does not remove it from Git history.

## Engineering workflow

- Inspect relevant files and current repository state before editing.
- Make focused changes; avoid unrelated refactors.
- Add or update tests for behavior changes, especially authorization, safety boundaries, and OCI error handling.
- Validate formatting, linting, tests, and builds using commands actually defined by the project.
- Never claim a command or test passed unless its output confirms success.
- Keep API errors useful but sanitized; do not leak credentials or private key paths.
- Handle OCI SDK configuration errors, authentication failures, service errors, pagination, and empty results explicitly.
- Use pagination for OCI list operations when the endpoint is expected to return complete inventories.
- Keep frontend status labels aligned with actual backend capabilities.

## Documentation requirements

- Keep README.md as the primary user-facing overview: project purpose, scope, current status, architecture, setup, security, and roadmap.
- Use this file for AI coding-agent operating guidance, not as a replacement for product documentation.
- Document limitations honestly. Distinguish implemented capabilities from planned work.
- Use generic examples; never publish real tenancy OCIDs, user OCIDs, domains, credentials, or private infrastructure details.

## Git conventions

- Use Conventional Commits with a scope where appropriate.
- Format: type(scope): imperative description.
- Use lowercase type/scope and concise descriptions.
- One logical responsibility per commit.
- Do not commit secrets or local environment files.

## Definition of done

A change is complete only when:
- Its behavior matches the project scope and safety rules.
- Relevant tests or validation have been run and their results are known.
- Documentation reflects the actual implementation.
- No secrets or sensitive environment details are included.
- The change is reviewable and limited to its stated purpose.
