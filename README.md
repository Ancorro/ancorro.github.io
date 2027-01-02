# Portfolio

Source for my personal portfolio home page, live at **[steven.cloud.run](https://steven.cloud.run/)**.

Cloud Run serves the static portfolio. GitHub Pages only redirects old links. The homepage introduces me,
linking to my featured projects, experience, and skills.

## Linked projects
- **[Parallel Logic Expert with Operator Routing](https://steven.cloud.run/logic-expert/)** — interactive project page ([code](https://github.com/Ancorro/logic-expert-public)).
- **Guidance — Agentic Field Technician Assistant** — 1st place, BeaverHacks 2026 ([code](https://github.com/ekanshArora123/beaverhacks2026)).
- **Waste Treatment Completion Company** — leading software engineer, senior capstone project ([project page](https://hlwa-portfolio.github.io/)).
- **[AI Modeling for HIV Antibody Research](https://steven.cloud.run/esm3-banb/)** — ESM3 / LoRA / VAE course project with a full write-up.
- **Deck — Multi-Agent Orchestration and Control Panel** — parallel LLM coding agents and a phone/desktop control panel for them ([code](https://github.com/Ancorro/deck)).
- **How Pauli Signs Reduce Qubit Calibration for Graph States** — exact proof for the six-qubit ring (4 to 3 sites) and exhaustive search over 12,111 connected graphs (3,893 reduced, 32.14%) ([paper](https://github.com/Ancorro/public-research/blob/main/signed-frames/paper.pdf), [code](https://github.com/Ancorro/public-research/tree/main/signed-frames)).
- **Reproducing Two 2026 ML Papers from the Text Alone** — order-only on-policy distillation (O3PD) and a fix for softmax and cross-entropy, rebuilt without the authors' code ([O3PD code](https://github.com/Ancorro/o3pd), [softmax code](https://github.com/Ancorro/softmax-fix)).

- **Optimistic Value Tables for Decentralized LLM Team Coordination** — extending EXCEL to Qwen3-1.7B and 4B teams under label-permutation controls ([code](https://github.com/Ancorro/explicit-coordination)).

## Projects grid
Project cards and their detail dialogs come from `data/projects/<slug>.json` (format in
`data/projects/SCHEMA.md`), with media in `assets/projects/<slug>/`. Each card shows one uniform
thumbnail (`thumb.jpg`, a 16:10 duotone crop) made by `python tools/make_thumbs.py`; the full-colour
hero and gallery media appear only in the dialog. After editing an entry run
`python tools/build_projects.py`; it writes static cards into `index.html` (works without JavaScript)
and embeds the data for `assets/components/project-dialog.js`.

## Structure
- `index.html` — the portfolio page
- `index.css` — styles (Eggshell & Bitter-Orange theme)
- `assets/images/favicon.png` — site icon
Run `uv run tools/sync_research.py` to refresh the static paper list from Elk Rock AI before publishing. Run `uv run --with playwright python tools/check_portfolio.py` with Chrome installed to check the portfolio.
