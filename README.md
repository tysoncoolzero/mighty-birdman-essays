# Mighty Birdman: Living Essays

An openly AI-assisted news and essay publication. The owner directs publication; AI helps research, draft and check, with fallibility disclosed.

A thin static publication with an inspectable source map and visible open edges.

Run `python3 scripts/verify_essay.py --root .`, `python3 scripts/privacy_sweep.py`, `python3 scripts/build.py`, and `python3 scripts/check_links.py`. The link check uses public HTTP GET requests with bounded timeouts. No model calls are made by these scripts.

Open `_site/index.html` locally. Content uses JSON frontmatter inside YAML delimiters, a strict YAML-compatible subset. The local renderer handles headings, paragraphs, images and links; it is not a general Markdown engine. Quarto configuration is included as an optional route, not locally qualified.

## Editorial path

Newsroom story -> source node / synthesis line / application receipt -> structural and privacy checks -> link report -> owner-approved Git commit -> static publication -> Substack link -> reader correction -> new reviewed edition.

Private drafts remain outside this repository. Add only reviewed public content. See newsroom/INTAKE.md. Keep approved figures beside essays under assets; relative image links are portable. Do not embed a remote tracker.

## Remote setup pending

No remote URL is configured. Deployment requires owner approval, repository creation, a first push, Pages configured for GitHub Actions, and Discussions enabled. Then enable the PUBLISH_ENABLED repository variable and use manual workflow dispatch. Public commits must use an owner-selected public or no-reply identity. The local clone contains no commit yet.

Automated privacy checks are heuristic, not proof of absence. Review the exact Git diff and rendered site before the first push. Do not paste credentials into any file.
