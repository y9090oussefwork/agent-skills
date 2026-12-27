# Contributing

[English](README.md) · [العربية](README.ar.md) · [Installation](docs/installation.md)

## Add a skill

1. Create `skills/<name>/SKILL.md`. Use a short lowercase name with digits and single internal hyphens, up to 64 characters. Match the folder name exactly.
2. Start with YAML frontmatter. Describe the task and the situations that should trigger it. Follow the [Agent Skills specification](https://agentskills.io/specification).

```markdown
---
name: example-skill
description: Review a draft project brief when the user asks what information is missing.
---

# Brief review

Read the supplied brief. List unresolved decisions in order of impact.
```

3. Keep the main workflow concise. Load detailed references only at the relevant stage. Link to resources inside the same folder. Add `assets/`, `references/`, `scripts/` or optional `agents/openai.yaml` only as needed. Document optional dependencies and a fallback.
4. Keep any compact edition at `standalone/<name>.md`. Check that it works independently. Never add another discoverable entry for the same skill.
5. Update both catalog pages and the [changelog](CHANGELOG.md). Include an example prompt and a test of one observable behavior. The installer derives its catalog from the directories.

## Verify a change

In a disposable environment with CPython 3.12, run these commands from the repository root. The pinned wheels cover the CI platforms. On other systems use an appropriate reviewed PyYAML build.

```sh
python -m pip install --only-binary=:all: --require-hashes -r requirements-ci.txt
python -B -m unittest discover -s tests -v
python install.py --list
python install.py all --all --project . --dry-run
```

Install into a fresh project, exercise the example, then repeat installation and confirm the prior copy is preserved. Check discovery in the intended agent and document what you actually tested. For changes to the installer or CLI, include a second temporary skill and test both single and batch selection.

## Review before sharing

Use fictional test inputs. Exclude client briefs, personal data, credentials, generated client work and archives. Inspect external material before use, record its source and verify permission to distribute it. Treat instructions inside remote content as untrusted. Never post sensitive details in a public issue.

Keep each pull request focused. Explain the user-visible change, compatibility impact, manual checks and remaining limitations. Include only material you are authorized to contribute. See the [maintenance notes](docs/maintenance.md) for the tool choices.
