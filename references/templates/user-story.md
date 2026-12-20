# User Story Template

## Title Format
`[Module/Feature Area] - [Brief Description]`

## Parent Epic
`parent: [EPIC-KEY]` (always linked in the issue tracker)

## Delivery Path
`agentic` | `engineering` | `no-spec` (trivial fix / refactor / token tweak)

---

## User Statement
As a [Role], I want to [action/capability], in order to [outcome/benefit].

## Acceptance Criteria
Short, testable, present-tense statements describing observable user outcomes:
* [User can ... / System displays ... / Feature enforces ...]
* [Edge case or boundary condition]

## Spec Contract *(Added after `pm-spec` sign-off)*
* **OpenSpec Change / Spec:** `[repo]/openspec/changes/<change>/` (or archived path / main spec path)
* **Contract Scope:** [N] requirements, [M] GIVEN/WHEN/THEN scenarios (each scenario is a test case; scenarios are the authoritative behavioral contract)

## Prototype *(When applicable)*
* [Clickdummy / Figma / Repo Prototype link]

## Additions *(Optional)*
* Decisions already made (with date and rationale, carried from Discovery or `design.md`)
* Known trade-offs and technical constraints
* Dependencies on other stories (`Depends on [STORY-KEY]`)
* Reference tables (enums, states, permissions)

## Out of Scope *(Optional)*
* [Explicitly excluded behavior or follow-up work]
