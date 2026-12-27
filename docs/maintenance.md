# Maintenance notes

## Packaging review · 2026-12-27

The source archive contained one complete skill, six references, four assets, two Python helpers, Codex metadata, a single-skill installer and six tests. The separate Arabic form matched the bundled form byte for byte. The standalone version embeds the same source library with one extra heading level and provides a shorter interview and production checklist. Keep that edition outside discovery. Never include original archives, working briefs or client material in a release.

**Acceptance check.** A new user can discover one entry, choose an agent and scope, preview an install, and get a complete independent copy. A repeated install must preserve the first copy. A contributor can add a second skill without changing the installer.

| Reviewed option | Coverage and constraints | Decision |
|---|---|---|
| [skills 1.12.2](https://github.com/vercel-labs/skills/tree/248fea646fa7fdc2ebee05b7c083550047bc884b) · [MIT](https://github.com/vercel-labs/skills/blob/248fea646fa7fdc2ebee05b7c083550047bc884b/LICENSE) | GitHub selection, agent targeting and updates. Needs Node, network and a review of existing destinations. Telemetry is configurable. | Use the published CLI unchanged for optional remote installs. No network client to maintain here. |
| [OpenAI skill installer](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-installer) · [Apache-2.0](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-installer/LICENSE.txt) | Downloads selected directories to Codex. Requires network and targets one destination. | Use separately for a Codex download check. Keep the supplied offline installer for shared and Claude locations, batch previews and collision checks. |
| [skills-ref](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref) · [Apache-2.0](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/LICENSE) | Reference validation with Python dependencies. Does not check this library's links, discovery paths or copy behavior. | Consult the [standard](https://agentskills.io/specification) and validator for metadata rules. Test repository invariants directly. |

These upstream licenses allow commercial use, modification and redistribution subject to their terms. No tool source is vendored. Each option is available without a paid service. The project license is a separate decision.

Tests use [PyYAML 6.0.3](https://github.com/yaml/pyyaml/tree/6.0.3) ([MIT](https://github.com/yaml/pyyaml/blob/6.0.3/LICENSE)) for safe YAML parsing. The installer and skill helpers require only Python's standard library. CI uses [checkout](https://github.com/actions/checkout) and [setup-python](https://github.com/actions/setup-python) under MIT, pinned by commit with read-only access. For upgrades review each upstream change and license, refresh pins and wheel hashes from the publisher, and rerun the isolated install and validation steps in [Contributing](../CONTRIBUTING.md).

## Local verification · 2026-12-27

- Baseline on Windows with Python 3.12 passed all six supplied tests. The original installer selected one hardcoded folder. A temporary second skill now appears automatically and can be installed separately or in a batch.
- The local suite covers interrupted and damaged copies, pre-existing folders, links and junctions, path traversal, RTL output, missing work, duplicate previews and contrast boundaries. After the first CI run failed to parse a command ending in a YAML-sensitive colon, the command was quoted and a workflow parsing and permission check was added.
- Two isolated discovery sessions passed. Codex CLI 0.153.4 reported one enabled project skill and Claude Code 2.1.170 listed its slash command. The skills CLI found one entry and copied it to the shared Codex/Antigravity location and the Claude location. Antigravity's native chat was not exercised.
- One separate, simulated Arabic interview for an adult literacy initiative stayed within the requested first round. It retained the requested two directions and asked about access to classes. This checks instruction following only. No live clients, design outputs or paid media tools were involved.
- Anonymous GitHub discovery returned one skill. Named and wildcard CLI installs matched all 14 source files byte for byte in temporary projects. The OpenAI installer fetched the skill separately and all seven utility tests passed against that copy.
- For each published revision check the [CI runs](https://github.com/y9090oussefwork/agent-skills/actions/workflows/validate.yml) and test a clean GitHub install in a disposable project before recommending it.
