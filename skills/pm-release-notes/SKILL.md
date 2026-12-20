---
name: pm-release-notes
description: Generate customer-facing release notes from completed sprint/epic tracker tickets (Path B), archived OpenSpec Changes (Path A), or both. Filters out internal work and translates shipped changes into clear user benefits.
---

# PM Release Notes

Turns verified shipped work from either delivery path into clean, customer-facing release notes.

## Before You Start

1. Read `workspace.yaml` and `PRODUCT_CONTEXT.md` in the PM Workspace.
2. Read the template at [release-notes.md](../../references/templates/release-notes.md).

## Workflow

### 1. Gather Shipped Work
Confirm the source with the user (or use arguments):
- **Archived OpenSpec Changes (Path A):** Read `proposal.md` and delta `specs/` from `<repo>/openspec/changes/archive/[date]-[name]/` (giving exact verified user-visible behavior).
- **Completed Sprint or Epic (Path B):** Fetch Done/Closed items from the tracker configured in `workspace.yaml`.
- **Combined:** Merge both sources and deduplicate by Story key (`x-story` in `.openspec.yaml` vs. tracker ticket key).

### 2. Classify & Filter
Sort every shipped item into customer-facing buckets and drop internal work:
- **New Features:** New user-facing capabilities.
- **Improvements:** Enhancements to existing user workflows or options.
- **Bug Fixes:** Customer-impacting fixes only (omit minor/internal fixes).
- **Exclude:** Refactors, infra, CI, dev tooling, tech debt, internal migrations with no user-visible change.

### 3. Draft Customer-Facing Copy
Write concise, benefit-first copy following [release-notes.md](../../references/templates/release-notes.md):
- Lead with what the user can now do and why it matters.
- Use plain product language (no internal ticket keys, function names, or architecture jargon).
- Group related Stories under one cohesive theme rather than listing ticket-by-ticket fragments.
- Verify every claim matches what actually shipped in the archived Change or Done ticket; never oversell unshipped scope.

### 4. Review & Save
Show the draft for review and save the approved version to `reports/release-notes/[YYYY-MM-DD]-[slug]-release-notes.md` in the PM Workspace.

## Rules

- **Fact-grounded only:** Describe only behavior verified as shipped.
- **User benefit over implementation:** Never leak internal engineering terms or ticket IDs into customer-facing text.
- **Clean prose:** Avoid hype filler and em-dashes.
