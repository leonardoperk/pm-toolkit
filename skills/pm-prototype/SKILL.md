---
name: pm-prototype
description: Turn a customer opportunity, feature-request ticket, or PRD section into a discovery prototype: diverge across 3+ solution directions (Opportunity Solution Tree), evaluate risks with Assumption Mapping, commit to one direction (or an A/B pair), and build a clickable prototype in the PM Workspace for fast feedback. Use when solution direction is uncertain and needs validation before writing specs or spending engineering time.
---

# PM Prototype (Discovery Prototype)

Explores solution directions outside the production repository so you validate **desirability and direction** before committing engineering or SDD effort.

## Before You Start

1. Accept input as an Opportunity (from `pm-signals` / `pm-compete`), a tracker ticket, a PRD section, or pasted text.
2. Read `workspace.yaml` and `config/design-system.md` (if present). Read [assumption-mapping-matrix.md](../../references/frameworks/assumption-mapping-matrix.md) for step 3.
3. Set folder: `projects/prototypes/[slug]/` in the PM Workspace. If `brief.md` already exists there, resume at the Feedback Loop instead of restarting.

## Workflow

### 1. Reframe Request into Opportunity (Diverge)
- Separate the requested solution from the underlying **opportunity** (user problem/need, phrased in one sentence with no solution inside).
- Clarify who has the problem, how often, what they do today, and what makes this a win vs. a waste.
- Propose **3 or more genuinely distinct directions** (for example: the requested approach, a minimal version solving 80%, and a structurally different flow). Do not propose three minor cosmetic variants.

### 2. Rough Clickable Drafts
- Build one quick, plain-styled interactive draft per direction in `projects/prototypes/[slug]/drafts/` (fake data, core interaction only, no design system yet). Non-UI directions get a concise one-paragraph flow sketch.
- Walk through the drafts with the PM. Revise, merge, or drop directions until clear candidates remain.

### 3. Assumption Mapping & Direction Commit
- List only the assumptions that **differ** between remaining directions and map them on importance x evidence (`assumption-mapping-matrix.md`).
- Recommend **one direction** when deciding assumptions are well-backed or testable cheaply; recommend an **A/B pair** only when a leap-of-faith behavioral assumption can actually be observed by someone in the feedback loop.
- Write and confirm `projects/prototypes/[slug]/brief.md` containing:
  - Opportunity, Chosen Direction (or A/B variants), User & Job, Core Flow (3 to 6 steps), Out of Scope, `Decides if` (what feedback confirms or kills the bet), Open Risks, and Assumption Matrix.

### 4. Build & Verify Clickable Prototype
- Connect the design system in order of preference: Figma integration -> product component library (read-only) -> `config/design-system.md` -> neutral plain styling (never invent a fake brand look).
- Build a playable, end-to-end clickdummy of the core flow in `projects/prototypes/[slug]/` (variants in `a/` and `b/`): realistic fake data (never real customer PII), no backend/auth, state held in page.
- Open it in a browser, click through every step of the core flow, and fix any dead clicks or broken state before hand-over.

### 5. Hand Over & Feedback Loop
Summarize the direction, `Decides if`, click path, design source, out-of-scope items, and files.
- **When feedback returns:** compare against `Decides if` in `brief.md`:
  - *Direction holds:* record verdict in `brief.md`; ready to feed directly into `pm-prd` (big initiative) or `pm-spec` (single Story).
  - *A/B winner:* archive loser under `archive/`, record winner in `brief.md`.
  - *Direction fails:* log why in `brief.md` and return to Step 1 with the new learning.

## Rules

- **Diverge before converging:** Never build a polished prototype before committing to a direction.
- **Discovery only, never production code:** Discovery prototypes live in the PM Workspace (`projects/prototypes/`) and are **never** merged or committed into a product repository.
- **No real personal data:** Replace any real user/customer PII from tickets with realistic fake data.
