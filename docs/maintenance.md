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

## Short video editorial research · 2026-12-30

The library already handles bilingual discovery, local references and offline installation. Keep them unchanged. The brief calls for an independent, evidence-led strategy that also works without a script request. Reviewed these public text resources before authoring. None supplies a self-contained workflow for a research-only request, Arabic spoken and visual direction, and a comparable one-action measurement plan with source and attribution limits.

| Source at review | What it helps with | Fit, costs and upkeep |
| --- | --- | --- |
| [Arabic TikTok scripts](https://github.com/AmjadShakhshir/awesome-claude-arabic/blob/11fe6efd2feee7ef13cec00604ec4e14ac93f14f/skills/tiktok-viral-scripts.md) and [CC0](https://github.com/AmjadShakhshir/awesome-claude-arabic/blob/11fe6efd2feee7ef13cec00604ec4e14ac93f14f/LICENSE) | Arabic starting prompt and shooting cues save initial outlining. | Site markup and fixed idea counts would require repackaging. No account-specific measurement procedure. |
| [Viral Reel Playbook](https://github.com/s77sh/viral-reel-playbook/blob/9f67857d5939b5b9c704e1b077698155c6a2d360/SKILL.md) and [MIT](https://github.com/s77sh/viral-reel-playbook/blob/9f67857d5939b5b9c704e1b077698155c6a2d360/LICENSE) | Creator examples help illustrate retention choices. | Creator heuristics need evidence checks, localized examples and a separate measurement method. |
| [Short-form Video Script](https://github.com/social-media-skills/skills/blob/f28cef2b7067ec64e79c9d85421c022c06659e03/skills/short-form-video-script/SKILL.md) and [MIT](https://github.com/social-media-skills/skills/blob/f28cef2b7067ec64e79c9d85421c022c06659e03/LICENSE) | A detailed production outline saves formatting work. | Routes to companion skills and a publishing service. Standalone use would require replacing those assumptions and checking numerical claims. |

These texts can be consulted without a paid service. MIT permits commercial reuse, modification and distribution with the required notices. CC0 allows broad reuse subject to its terms. No external template, dependency, customer content or publishing client is included. The new guidance is original. Refresh the [source review](../skills/reels-strategy/references/evidence.md) against first-party pages when platforms change. Test localized examples and link destinations again before distribution.

## Reels Strategy verification on Windows

- The original library already supported multiple skills. No installer, existing skill, external service or access change was required. With two entries, the offline installer requires a named selection or an explicit batch.
- The metadata validator and 21 library tests passed with Python 3.12. A clean named installation matched all seven files in both target directories. A repeat refused replacement and preserved both copies. Codex CLI 0.153.4 discovered one enabled project entry in an isolated home. Native Claude Code and Antigravity sessions were not tested for this addition.
- Simulated editorial checks used two fictional requests and one repeat. The first produced a 20-second face-free demonstration for a clothing alterations shop but its caption implied an unverified shop procedure. The revised instructions extend offer verification to captions and end cards. A repeat kept the demonstration in the viewer's hands and the same save action.
- A metrics-only request returned 60% relative viewing time for 18 seconds of a 30-second video, 10 shares and 3 saves per 1,000 accounts reached. Completion and message attribution stayed unknown. These are instruction checks. There was no publication or measurement of actual audience behavior.

## Resource requests in short videos · 2026-12-30

The current skill already covers a useful reveal and a primary action. The missing editorial decision is what to give a viewer who asks for help applying that reveal, and what to say if delivery is unavailable. Reviewed the following public texts and their licenses before extending the existing material.

| Source | Useful coverage | Gap for this update |
| --- | --- | --- |
| [SkillMedev](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/skills/instagram-post-builder/SKILL.md) · [MIT](https://github.com/SkillMedev/skills/blob/97a13607d669157a4a16d5ba79b77f208319f7b9/LICENSE) | Packages a post around a specific action and includes a comment example. | Assumes a separate trend input. The requested resource and receipt checks would need separate work. |
| [Vidual Labs](https://github.com/vidual-labs/digital-marketing-skills/blob/dd2540512398693bd41e7f761b0fb3c8607290c2/skills/marketing/instagram-organic/SKILL.md) · [MIT](https://github.com/vidual-labs/digital-marketing-skills/blob/dd2540512398693bd41e7f761b0fb3c8607290c2/LICENSE) | Helps plan profile links and message experiments. | Account growth guidance needs platform verification. It does not prepare a usable resource or an offline fallback. |
| [Scayver](https://github.com/scayver/marketing-skills/blob/18243d7675fa83638f20c660e31311c1bf03294d/skills/social-content-planner/SKILL.md) · [MIT](https://github.com/scayver/marketing-skills/blob/18243d7675fa83638f20c660e31311c1bf03294d/LICENSE) | Helps brainstorm formats and ideas across channels. | Replacing topic selection would duplicate local work and still leave delivery checks open. |

All three can save drafting time. The MIT terms allow commercial modification and redistribution with the required notices. No external code or copy is needed. Reuse the existing guides and shoot sheet, adding original editorial examples. This keeps maintenance local, requires no paid tool or account access and sends no viewer information. Review [platform sources](../skills/reels-strategy/references/evidence.md) and test the intended route in the relevant account before offering delivery. This library only drafts content.

**Verification on Windows.** The metadata validator, 21 library tests and catalog preview passed. A disposable project received eight matching files in each of two destinations. The repeat attempt preserved them. The standalone and packaged discovery text matched. Reviewed the permissions example in three simulated situations. A verified private route can offer the text in one reply, an unavailable route carries it in the caption, and a topic-only request stops at the aid description. Checked the sample arithmetic for distinct requests and attempts. No real messaging, audience testing or account configuration took place. Refresh previously installed copies explicitly using the [installation guide](installation.md).
