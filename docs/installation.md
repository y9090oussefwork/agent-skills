# Installation and maintenance

[English overview](../README.md) · [نظرة عامة بالعربي](../README.ar.md) · [Skill catalog](../skills/)

Choose one method for a given skill and scope. Review the instructions for [Premium Brand Studio](../skills/premium-brand-studio/SKILL.md) or [Reels Strategy](../skills/reels-strategy/SKILL.md), any scripts and the source before installing. Use a private workspace for briefs and campaign work. Install in the environment where the agent actually runs.

## From GitHub

The optional [skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) needs network access. Version 1.12.2 requires Node.js 22.20.0 or newer. Keep Git available. Run the first command to inspect the catalog and the second to install one skill.

```sh
npx skills add y9090oussefwork/agent-skills --list
npx skills add y9090oussefwork/agent-skills --skill premium-brand-studio
```

For every skill, use `npx skills add y9090oussefwork/agent-skills --skill '*'`. In Windows Command Prompt, use double quotes around the asterisk. Avoid `--all` in this CLI unless you want all supported agents without prompts. For a specific target, append `-a codex`, `-a claude-code` or `-a antigravity`. Append `-g` for user scope. The CLI may create links and a lockfile. Use `--copy` for regular copies.

Review existing installations before confirming an update. The [CLI documents telemetry](https://github.com/vercel-labs/skills#telemetry) and its opt-out. Set `DISABLE_TELEMETRY=1` in the environment before starting it to disable telemetry and associated audit requests. The local installer below works offline.

## From a checkout

Download the repository or clone it once.

```sh
git clone https://github.com/y9090oussefwork/agent-skills.git
cd agent-skills
```

Use Python 3.9+ with no extra packages. On Windows replace `python3` with `py -3`. Run from the checkout and replace example paths with an existing project directory.

```sh
python3 install.py --list
python3 install.py codex --project "/path/to/project" --skill premium-brand-studio --dry-run
python3 install.py codex --project "/path/to/project" --skill premium-brand-studio
```

For a personal install across the supported clients, use this pair instead.

```sh
python3 install.py all --personal --all --dry-run
python3 install.py all --personal --all
```

- The first argument selects `codex`, `claude`, `antigravity` or `all`. The last choice writes once to each distinct destination.
- Select skills with `--skill NAME`, `--skill NAME_ONE NAME_TWO` or `--all`. Use names from `--list`. A single-skill checkout still accepts the original `python3 install.py all --personal` shorthand. Once there are multiple skills, selection is required.
- Scope is either `--project PATH` or `--personal` (alias `--user`). A project install may become visible to teammates through version control.
- The installer checks every selected destination before copying, rejects links and junctions in the skill and destination folders, and verifies each staged file before publishing its directory. It never intentionally replaces an existing copy. On an I/O failure, earlier completed destinations may remain. Check the reported paths before retrying.

## Manual copy or download of one folder

Copy [premium-brand-studio](../skills/premium-brand-studio/) intact, including all children. To fetch just the skill working tree with Git, choose an empty location and run the following.

```sh
git clone --filter=blob:none --sparse https://github.com/y9090oussefwork/agent-skills.git
cd agent-skills
git sparse-checkout set skills/premium-brand-studio
```

| Tool | Final project location | Final personal location |
| --- | --- | --- |
| [Codex](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex) | `.agents/skills/premium-brand-studio/` | `~/.agents/skills/premium-brand-studio/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/premium-brand-studio/` | `~/.claude/skills/premium-brand-studio/` |
| [Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/premium-brand-studio/` | `~/.agents/skills/premium-brand-studio/` |

Here `~` means the user home folder. The shared location works for both Codex and Antigravity. Antigravity also supports `~/.gemini/config/skills/`, which takes precedence and may be chosen by the external CLI. Check for another copy there before troubleshooting. Codex users can alternatively ask `$skill-installer` to install `skills/premium-brand-studio` from `y9090oussefwork/agent-skills`.

## Verify discovery

1. Make sure `SKILL.md` sits directly inside the named folder, alongside `references/`, `assets/`, `agents/` and `scripts/`. Open a fresh session in your target project.
2. In Codex, type `$premium-brand-studio`. In Claude Code or Antigravity, type `/premium-brand-studio`. If slash commands are unavailable, mention the skill by name and ask for the brief.
3. Try “Interview me for a new identity. Ask only the first round.” Expect a short interview about the organization, purpose, existing assets and number of directions. A complete approved brief can skip these questions.
4. If discovery fails, check the running agent's actual home, project root and enabled skills. The [standalone file](../standalone/premium-brand-studio.md) is for manual use only. It has no bundled scripts or templates.

## Verify Reels Strategy

Select `--skill reels-strategy` for a named install. Start a new session in the destination and use `$reels-strategy` in Codex or `/reels-strategy` in Claude Code or Antigravity. The [standalone Arabic guide](../standalone/reels-strategy.md) also works without an installer.

Try “My 30-second clip averaged 18 seconds and got 40 shares on 4,000 accounts reached. Interpret the results only.” Expect 60% relative watch time, 10 shares per 1,000 reached, and no inferred completion or sales count. For a shoot, try the examples in the [catalog](../README.md). Check that both the dialogue and the caption respect the actual offer. No analytics connection, publisher or extra dependency is required. Current source checks need web access.

## Update or uninstall

**CLI-managed install.** Check the scope with `npx skills list`. For a project, check changes with `npx skills check -p premium-brand-studio` and update with `npx skills update -p premium-brand-studio`. To uninstall, use `npx skills remove premium-brand-studio` and review the targets. Use `-g` for a global installation.

**Local or manual copy.** Preserve local edits outside all discovery directories. In a clean checkout on `main`, run `git pull --ff-only`, review changes and move the old installation to a backup location. Install the reviewed version and verify it before retiring the backup. To roll back, move the new folder aside and restore the old one. To uninstall, move the selected skill folder out of discovery and start a new session. A shared copy affects both Codex and Antigravity.

## Working without optional tools

The interview, sector selection and production checklists are plain Markdown. Without Python, record decisions and review progress manually. Without browsing, label source checks as pending. Without image generation, prepare editable alternatives and clearly mark unfinished work. The [utility guide](../skills/premium-brand-studio/references/tools.md) covers optional progress checks, HTML galleries and color contrast tests.

## أمثلة إضافية

- «عايز ٤ اتجاهات لبراند أزياء، والاسم والنقشة الحالية ثابتين. اسألني عن الناقص بس».
- «استكشف ١٠٠ فكرة سريعة ونفّذ أفضل ٣ بس» طلب مختلف عن «عايز ١٠٠ هوية كاملة على دفعات مع سجل تقدّم».
- «راجع سجل المشروع وكمّل من أول اتجاه ناقص من غير ما تعيد أسئلة البريف».
