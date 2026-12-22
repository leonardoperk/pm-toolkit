---
name: pm-launch
description: Turn verified shipped work (archived OpenSpec Changes, completed sprints/epics, or PR/release lists) into multi-audience launch communications: customer-facing release notes, internal Sales & CS enablement briefs (pitch, target accounts, caveats, FAQ), admin/breaking-change notices, and a GTM readiness check.
---

# PM Launch

Produces accurate, multi-audience launch material from a **single verified source of shipped truth**, replacing disconnected changelog drafts and ad-hoc Sales/CS Slack updates.

## Input Contract

- **Accepted channels:** Archived OpenSpec Changes (`<repo>/openspec/changes/archive/[date]-[name]/`), completed sprint/Epic tickets from tracker (`workspace.yaml`), merged PR / git tag list, or pasted shipped-item summary. Works standalone without `workspace.yaml`.
- **Hard minimum:** Verified list of shipped changes with observable user behavior (and any known limitations/tier rules). Refuse to draft release claims from unshipped roadmap tickets or vague feature titles; verify status first.
- **Graceful degradation:** Optional `workspace.yaml`, `PRODUCT_CONTEXT.md`, `config/company-context.md` (tiers/segments), and `pm-docs-review` report. If packaging/tier entitlement or rollout flag status is missing, mark explicitly as `[TBD - confirm tier/GA status before sending]` instead of guessing.

## Modes (Select One or More)

- `external`: Customer-facing Release Notes only (Section A of template).
- `internal-enablement`: Sales & CS Enablement Brief only (Section B).
- `admin-breaking`: Admin / Breaking Change & Migration Notice (Section C).
- `full-launch` *(default for major Epics/releases)*: All applicable sections (A + B + C if breaking + D GTM Readiness Checklist).

## Before You Start

1. Read `workspace.yaml`, `PRODUCT_CONTEXT.md`, and `config/company-context.md` (if present).
2. Read [launch-brief.md](../../references/templates/launch-brief.md).
3. Confirm target mode(s), audience tone, and release window/version label.

## Workflow

### 1. Gather & Deduplicate Shipped Work
- **Archived OpenSpec Changes (Path A):** Read `proposal.md`, delta `specs/`, and `design.md` (exact verified behavior + known limits/trade-offs).
- **Completed Sprint / Epic / PRs (Path B):** Pull Done/Closed items or merged PR descriptions.
- **Combined:** Merge sources and deduplicate by Story key (`x-story` in `.openspec.yaml` vs. tracker ticket key).
- **Feature Flag / GA Check:** Exclude dark-launched or internal-only beta items from `external` release notes; route them to internal notes only if explicitly flagged `beta-only`.

### 2. Classify & Filter
Sort every shipped item:
- **New Features:** New user-facing capabilities.
- **Improvements:** Enhancements to existing workflows or options.
- **Bug Fixes:** Customer-impacting fixes only (omit minor/internal fixes).
- **Breaking / Migration Changes:** Any changed contract, permission, default, or deprecated workflow affecting admins/integrations.
- **Exclude:** Refactors, CI, infra, dev tooling, tech debt, internal migrations with no user-visible change.

### 3. Draft Requested Audience Outputs
Use [launch-brief.md](../../references/templates/launch-brief.md):
- **External Release Notes (A):** Benefit-first plain product language. Group related Stories into cohesive themes instead of ticket-by-ticket fragments. Zero internal ticket keys, function names, or hype filler.
- **Internal Sales & CS Enablement (B):** 15-second pitch, target accounts/segments, tier/entitlement rules, **honest limitations & caveats** (what it does *not* do yet), expected FAQ/objections, docs/demo links.
- **Admin / Breaking Changes (C):** Affected configs/roles, exact effective date, required customer action, sunset window.
- **GTM Readiness Checklist (D):** Flag status, docs approved (`pm-docs-review`), analytics verified (`pm-outcome`), frontline briefed, rollback owner.

Verify every claim traces back to a shipped artifact; never oversell unshipped follow-up scope.

### 4. Review & Save
Show the draft for PM review and save the approved version to `reports/launch/[YYYY-MM-DD]-[slug]-launch-brief.md` in the PM Workspace.

## Rules

- **Fact-grounded only:** Describe strictly verified, GA-ready behavior (mark beta/flag items explicitly).
- **No internal leaks externally:** Ticket IDs, code terms, and unapproved roadmap promises never enter customer-facing copy.
- **Clean prose:** Plain, direct phrasing; zero hype filler and zero em-dashes.
