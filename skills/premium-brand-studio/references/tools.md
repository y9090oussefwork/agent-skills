# Optional local tools and reproducible checks

Use Python 3.9+ with its standard library if available. Resolve script paths relative to the installed skill's SKILL.md, then pass a separate, writable project directory. Examples below assume the current directory is the skill. On Windows, use the available Python 3 launcher. These utilities check records and colors offline. They cannot generate design work, judge taste or verify the truth of claims.

## Project records

Use regular local files inside the project. Copy approved inputs into place first. The audit rejects links and Windows junctions. Use trusted, self-contained previews. SVG files stay embedded as images in the gallery.

Run once in a fresh client location with the agreed count and language. The directory must not exist. Replace sample arguments, including the client path.

```sh
python3 scripts/studio.py init /path/to/client-work 4 --brand "Client name" --lang ar
python3 scripts/studio.py audit /path/to/client-work
```

- Keep project.json and numbered route.json records in the private working directory. Fill project.json shared keys with relative paths to brief, evidence ledger and comparison or single-route review. Keep the original count. Use a new version for scope changes. Keep all paths inside their project or route directory with forward slashes.
- Per route record exact ID, route name, seven brief structural choices, preview (a real PNG, JPEG, WebP or self-contained SVG), palette (a JSON file), and lists of real relative files per section. A multi-section document may be referenced across sections only when those sections actually exist. Do not use empty shells.
- Use controlled labels for matching decisions. The checker compares literal normalized text. It flags identical preview bytes and similar decision lists. For fewer than three changes review the flagged pair and revise. Document genuine constrained differences in difference_note, which cannot excuse zero structural changes. Detect visual duplicates yourself as different text or file metadata can fool a mechanical check.
- Set reviewed to true and add review_note only after visual inspection. Run audit after each batch and read next, pending, similar_routes and project_issues. It is normal for unfinished work to return 1. Reopen previous work instead of re-initializing on resume. Never treat route counts as proof of quality.

## Palette test and comparison gallery

Use the structure of the palette example below. Change roles and values per brief. Verify every real text/background pair and key UI state. Each array lists foreground, background and use. Select text for ordinary text, large only for qualifying large text, ui for essential graphical elements. Gradients, photos and translucent colors require sampling their final composite.

```json
{"colors":{"ink":"#10242A","surface":"#FFFFFF","button":"#285B50"},"pairs":[["ink","surface","text"],["surface","button","text"],["button","surface","ui"]]}
```

```sh
python3 scripts/palette.py /path/to/client-work/R001/palette.json --html /path/to/client-work/R001/proof-v1.html
python3 scripts/studio.py audit /path/to/client-work --gallery compare-v1.html
```

Both commands print JSON on a completed check. Exit codes are 0 for checked conditions met, 1 for outstanding issues, 2 for setup/input errors. Use a fresh HTML filename each time. The gallery is an index with relative image paths. Keep those previews in their relative folders if exporting it. It does not replace the client presentation or the content and production checks.

Without Python or file access, maintain equivalent records in the available document or chat and calculate contrast with a trusted tool where possible. Flag any unchecked pair. A tool limit must never silently reduce the number of requested directions.
