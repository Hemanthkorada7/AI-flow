# AI Software Factory
A reusable, dependency-aware project control repository. Python 3.10+; no third-party packages. The CLI is a deterministic task tracker, not an AI agent runtime.

## Start
```sh
python -m factory init office-app --idea "Offline Android office editor with light and dark themes"
python -m factory next office-app
python -m factory claim office-app DISC-001
python -m factory prompt office-app DISC-001
```
Paste the prompt into your authorized coding assistant and give it repository access. Save approved requirements and evidence in the project folder. Then:
```sh
python -m factory complete office-app DISC-001 --evidence "projects/office-app/REQUIREMENTS.md (reviewed and approved)"
python -m factory claim office-app PLAN-001
python -m factory prompt office-app PLAN-001
```
Have the architecture assistant create a plan JSON using the example below. Record approval and architecture; then complete PLAN-001 with real evidence and import the plan.
```sh
python -m factory complete office-app PLAN-001 --evidence "projects/office-app/ARCHITECTURE.md (reviewed and approved)"
python -m factory import-plan office-app plan.json
python -m factory next office-app
python -m factory status office-app
```
Example plan.json:
```json
{"tasks":[{"id":"APP-001","role":"P05","title":"Implement app foundation","depends_on":["PLAN-001"],"acceptance":["App builds and startup test passes"],"status":"BACKLOG","evidence":[]}]}
```
Repeat claim/prompt/complete for each ready task. Commit registry changes and handovers with code. Keep task registry mutations serialized through reviewed PRs to avoid lost updates. Evidence is recorded as text, not independently verified by this CLI. Use branch protection and human review to enforce genuine acceptance and approval. Project source may reside in a separate repository; record its URL, branch and commit in PROJECT_STATE.md.

## GitHub tasks
Push this repository; create issues using the task template, and link PRs. The registry is canonical; issues are optional mirrors. GitHub Actions validates task graphs and runs unit tests on push, PR and manual dispatch. It does not run AI agents or build target APKs automatically. A coding assistant or human must execute each generated prompt. Add target-specific build/test workflows during architecture planning.

## Departments
P00 Orchestrator; P01 Discovery; P02 Architecture; P03 Design; P04 Backend; P05 Application; P06 Integration; P07 QA; P08 Release; P09 Maintenance. Prompt files are reusable across product folders.
