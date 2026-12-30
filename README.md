# Agent Skills

**English** · [العربية](README.ar.md) &nbsp; / &nbsp; [Installation](docs/installation.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

[![Validate library](https://github.com/y9090oussefwork/agent-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/y9090oussefwork/agent-skills/actions/workflows/validate.yml)

A collection of independent [Agent Skills](https://agentskills.io/specification) for Codex, Claude Code, Google Antigravity and compatible tools. Install just the workflow you need. Each skill travels with its own instructions, references, templates and optional utilities.

## Skills

| Skill | What you can do | Languages |
| --- | --- | --- |
| [Premium Brand Studio](skills/premium-brand-studio/SKILL.md) | Interview a client, research a sector, develop the requested number of distinct identities, and prepare a guide, launch assets and a responsive website concept. | English · العربية |
| [Reels Strategy](skills/reels-strategy/SKILL.md) | Research short video strategy, choose useful topics, write shootable scripts, and evaluate retention, sharing and inquiries. | English · العربية |

**Reels Strategy** supports Instagram and Facebook Reels, TikTok and YouTube Shorts. Ask for a single stage or a complete campaign. It separates [platform evidence](skills/reels-strategy/references/evidence.md) from [creative choices](skills/reels-strategy/references/craft.md) and [experiments](skills/reels-strategy/references/measurement.md). An [Arabic standalone guide](standalone/reels-strategy.md) works in a chat without installation.

```text
$reels-strategy Plan a 20-second hands-only Reel for a trouser alterations shop.
Help customers remember what to bring. We have no customer footage or booking link.
```

Expect a filmable demonstration and one relevant next step. To install it alone, use `--skill reels-strategy` in the commands below.

For a [resource viewers can use](skills/reels-strategy/references/resources.md), try “Show what to test when a camera permission is denied. Include a paste-ready prompt, a save cue and a reason to follow. Private replies are unavailable.” Expect the full answer on screen and the prompt in an accessible caption.

### Premium Brand Studio

**Start with a brief.** Bring existing notes or fill in the [Arabic brief](skills/premium-brand-studio/assets/brief-ar.md). The interview adapts to the organization. A public initiative might need a service directory, a consultancy a booking journey. Ask for a specific number of complete directions or separate early sketches from final work.

[Interview](skills/premium-brand-studio/references/intake.md) · [Sectors](skills/premium-brand-studio/references/sectors.md) · [Research](skills/premium-brand-studio/references/sources.md) · [Art direction](skills/premium-brand-studio/references/art-direction.md) · [Production](skills/premium-brand-studio/references/production.md) · [Offline checks](skills/premium-brand-studio/references/tools.md)

## Quick install

With Git and Node.js available, run this in your project and choose the agent and scope when prompted.

```sh
npx skills add y9090oussefwork/agent-skills --skill premium-brand-studio
```

To select **every skill** while choosing the target agent yourself, use this command instead.

```sh
npx skills add y9090oussefwork/agent-skills --skill '*'
```

Review third-party CLI prompts and existing copies before confirming. For an offline preview and protection against replacement, use the [local installer](docs/installation.md).

## Use a skill

| Client | Project folder | Personal folder | Invoke |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` | `$premium-brand-studio` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` | `/premium-brand-studio` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/` | `~/.agents/skills/` | `/premium-brand-studio` |

**Manual install.** Copy the entire [skill folder](skills/premium-brand-studio/) into one parent folder above. Codex and Antigravity can share one copy. Open the target project in a new session. Other clients can use their own Agent Skills location. For chat-only use, attach the [standalone edition](standalone/premium-brand-studio.md) as context.

```text
$premium-brand-studio Interview me about a bilingual accounting firm in Egypt and the UAE.
We need two complete directions. The website should help a business owner request a consultation.
```

```text
/premium-brand-studio ابدأ معايا بريف مبادرة تعليمية مجانية. عايز هوية واحدة.
الأولوية إن ولي الأمر يعرف يسجّل، والمتطوع يلاقي طريقة يشارك بيها.
```

## Local installation and updates

From a reviewed checkout with Python 3.9+, preview and then install for your personal account. On Windows, use `py -3` in place of `python3`.

```sh
python3 install.py --list
python3 install.py all --personal --skill premium-brand-studio --dry-run
python3 install.py all --personal --skill premium-brand-studio
```

To update a local copy, review the changes, move the old copy outside discovery and repeat installation. To uninstall, move only that skill out of its installation folder. Check for shared use first. For CLI-managed copies, follow the [update and removal guide](docs/installation.md).

## Repository guide

| Location | Purpose |
| --- | --- |
| [skills/](skills/) | One independently installable folder per skill. Add `skills/<name>/SKILL.md` with matching metadata to extend the library. |
| [standalone/](standalone/) | Compact, single-document editions for manual use. |
| [install.py](install.py) | Offline installer for a project or your account. |
| [docs/](docs/) | Installation, verification and maintenance notes. |
| [tests/](tests/) | Metadata, links, isolation, installation and utility tests. |

Read [Contributing](CONTRIBUTING.md) before adding a skill. Keep client work and private briefs outside the repository.

**Requirements and limits.** The core instructions work without Python. Research needs internet access. Media quality and export formats depend on available tools. Without image generation, the skill can use editable vectors or annotated layouts. The helpers check files, progress and color contrast. Creative quality still needs human review. Large requests can resume from a private progress record.

**License.** No project license has been selected. Contact the owner for permission before redistributing or adapting the material.
