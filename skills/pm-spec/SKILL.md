---
name: pm-spec
description: Turn a Story (or Epic/PRD/prototype brief) into a signed-off OpenSpec Change in a product repository. Surfaces every ambiguity before writing specs, drives OpenSpec directly via its CLI, requires explicit sign-off on a Criterion-to-Scenario mapping table, records Epic/Story/PRD traceability in .openspec.yaml, and commits the spec on a feature branch.
---

# PM Spec

The seam between PM Discovery/Slicing and Delivery. Takes one Story (default `1 Story -> 1 OpenSpec Change`) to a zero-ambiguity behavioral contract, ready for either **Path A (`pm-build`)** or **Path B (`pm-handover`)**.

## Before You Start

1. **Resolve the Product Repo root** (current repo, argument, or `workspace.yaml -> repos`) and verify OpenSpec resolves cleanly:
   ```bash
   python ../../scripts/sdd_run.py --root "<repo>" --check-root
   ```
   Never `cd` into the product repo; run every repo command through `sdd_run.py --root "<repo>" -- ...`.
2. **Read the Product Repo's `AGENTS.md` and `openspec/config.yaml`.** Where repo rules are stricter than this skill, repo rules win.
3. **Verify the spec threshold** (from `AGENTS.md`):
   - Story (new capability, extension, or major UX redesign) -> **gets a spec**.
   - Bug fix -> **only** if it changes an existing specified scenario.
   - Internal refactor, docs-only edit, tooling, or token-only visual tweak -> **stop and skip OpenSpec**.

## Workflow

### 1. Gather Input & Traceability Metadata
Read the input Story (from tracker or pasted text), its **parent Epic key**, and any linked PRD or `projects/prototypes/<slug>/brief.md`.
Extract in the product owner's own words:
- **User statement**
- **Acceptance criteria**
- **Non-goals**
- **Target delivery path:** `agentic` (Path A) or `engineering` (Path B)

If statement, criteria, or non-goals are missing, ask the owner to supply them rather than inventing them.

### 2. Ambiguity Audit (Before Writing Any Spec)
Read the relevant product code and existing `openspec/specs/` first so questions reflect the live product.
For every criterion ask: *Could two reasonable engineers build different behavior from this sentence?*
- Collect all open readings and ask them in **one bundled round of numbered open questions**, each with your concrete proposal.
- Wait for answers and record each decision with date and owner wording. **Never choose silently between two valid readings.**

### 3. Feature Branch & Optional UI Reference Step
- Create a feature branch from an up-to-date default branch via `sdd_run.py` (named `<story-key>-<short-slug>`, e.g. `proj-42-backup-reminder`).
- Check `AGENTS.md -> Repo Profile -> UI reference`:
  - If the repo uses **Figma / Discovery Prototype**: link it; do not copy throwaway HTML into the repo.
  - If the repo explicitly uses an **in-repo prototype** (for example a solo app's `design-prototype.html`): settle visual choices now on this branch (using unversioned throwaway variants if comparing options; only the chosen design enters the versioned prototype).

### 4. Create OpenSpec Change & Record Traceability (Direct CLI)
Drive OpenSpec directly via its CLI (do not invoke OpenSpec's interactive chat skills):
1. Create the change:
   ```bash
   python ../../scripts/sdd_run.py --root "<repo>" -- openspec new change <branch-name>
   ```
2. Append traceability metadata to `<repo>/openspec/changes/<branch-name>/.openspec.yaml`:
   ```yaml
   x-epic: <EPIC-KEY>
   x-story: <STORY-KEY>
   x-prd: <relative-prd-path-or-none>
   ```
3. For each artifact (`proposal`, then `specs`, then `design`), fetch the repo's exact template, context, and rules first:
   ```bash
   python ../../scripts/sdd_run.py --root "<repo>" -- openspec instructions <artifact> --change <branch-name> --json
   ```
   - Write **`proposal.md`** (link the PRD instead of copying it; state Story key + Epic key + Non-goals).
   - Write delta **`specs/<capability>/spec.md`** (`ADDED` / `MODIFIED` / `REMOVED` Requirements with concrete `GIVEN/WHEN/THEN` scenarios). If writing a scenario uncovers a new ambiguity, stop and ask immediately.
   - Run `openspec validate <branch-name> --strict` via `sdd_run.py`.
   - Write **`design.md`** (owner product decisions with dates and rationales; persisted data/API contract impact and migration strategy).

### 5. Sign-Off Gate (Mapping Table)
**STOP here before writing `tasks.md` or handing over.** Put any remaining open questions **first**, numbered with proposals, followed by the mapping table:

| Owner Criterion | Requirement | Scenarios | Origin |
|---|---|---|---|
| owner wording | requirement name | scenario names | `from criterion` / `asked YYYY-MM-DD` / `added by agent: [reason]` |

- Every criterion and every scenario must appear.
- List Non-goals and settled Design decisions below the table.
- Wait for explicit approval in clear words. Record approval + date in the Story ticket (or in `design.md` if no tracker). If scenarios changed during review, update `design.md` to match.

### 6. Tasks (Path A Only) & Spec Commit
- **If Path A (`agentic`):** fetch `openspec instructions tasks --change <branch-name> --json` and write `tasks.md` (Red-Green test-first tasks). Any manual owner gates from `AGENTS.md` (e.g. pre-merge backup, optional device test) go as **plain non-checkbox lines** under `## Owner Gates` (stating whether due before or after merge) so automated tasks can reach 100% completion.
- **If Path B (`engineering`):** **skip `tasks.md`** (engineering owns implementation task breakdown).
- Run `python ../../scripts/sdd_run.py --root "<repo>" -- openspec validate --all --strict`.
- Commit locally on the feature branch (no push): `Spec: <summary> (<STORY-KEY>)`.

### 7. Hand Over
Summarize change name, branch, Epic/Story keys, requirement & scenario counts, and point cleanly to the next skill:
- Path A: `pm-build`
- Path B: `pm-handover`

## Rules

- **Direct OpenSpec CLI only:** Drive OpenSpec strictly through its CLI via `sdd_run.py`; never nest OpenSpec's interactive chat skills.
- **Owner's words stay intact:** Quote criteria and decisions faithfully.
- **Ask only product/behavioral questions:** Make technical choices (branch slug, CLI flags, file layout) yourself and report in one line.
- **Planning only:** Write zero production code in this skill.
