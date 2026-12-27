# Mighty Birdman: Living Essays

An openly AI-assisted news and essay publication. The owner directs publication; AI helps research, draft and check, with fallibility disclosed.

A thin static publication with an inspectable source map and visible open edges.

Run `python3 scripts/verify_essay.py --root .`, `python3 scripts/privacy_sweep.py`, `python3 scripts/build.py`, and `python3 scripts/check_links.py`. The link check uses public HTTP GET requests with bounded timeouts. No model calls are made by these scripts.

Open `_site/index.html` locally. Content uses JSON frontmatter inside YAML delimiters, a strict YAML-compatible subset. The local renderer handles headings, paragraphs, images and links; it is not a general Markdown engine. Quarto configuration is included as an optional route, not locally qualified.

## Editorial path

Newsroom story -> source node / synthesis line / application receipt -> structural and privacy checks -> link report -> owner-approved Git commit -> static publication -> Substack link -> reader correction -> new reviewed edition.

Private drafts remain outside this repository. Add only reviewed public content. See newsroom/INTAKE.md. Keep approved figures beside essays under assets; relative image links are portable. Do not embed a remote tracker.

## Publication and corrections

Website: https://tysoncoolzero.github.io/mighty-birdman-essays/

Repository and revision history: https://github.com/tysoncoolzero/mighty-birdman-essays

Reader corrections: https://github.com/tysoncoolzero/mighty-birdman-essays/discussions

Pages uses the checked Actions workflow. Publication is a manual dispatch with publish selected and PUBLISH_ENABLED set to true. Ordinary commits run checks without automatically deploying. No LLM API calls are made by this workflow. Hosted assistant editing can still consume allowance.

Automated privacy checks are heuristic, not proof of absence. Review the exact changes and rendered site before publication. Never paste credentials into a file.
