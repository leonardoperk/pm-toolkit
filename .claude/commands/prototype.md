---
description: "Turn a feature-request ticket into clickable prototypes: explore several directions in conversation, then commit to one (or A/B test two) and build it on the company's design system"
argument-hint: "[ticket key or link]"
---

# Prototype Command

You are executing the `/prototype` command. It takes a feature request that arrived as a ticket and works it out with the PM in conversation. The creative funnel stays wide open at first: several rough drafts clarify the direction before anything gets polished. Then the PM commits to one direction, or picks two for an A/B test, and you build an interactive, clickable prototype that shows the core functionality and can be played through end to end. The point is fast feedback on an idea without spending engineering time.

> **Origin.** Built at a previous job for the needs that came up there (feature requests from the customer success board, design system via Figma, validation through customer success), then generalized so it can be used at the next company. Until November 2026 it lived in my private setup; this is the version I've added here. Expect to tailor it there: where requests come from, the design system source, the front-end stack, and who validates with customers.

## Method

The funnel follows two frameworks by default:

- **Opportunity Solution Tree** (Teresa Torres): a feature request is a solution, a leaf of the tree. Go one level up to the **opportunity**, the user's problem or need behind the request, then generate several solutions for that one opportunity and compare them against each other instead of judging one idea on its own.
- **Assumption Mapping Matrix** (`templates/frameworks/assumption-mapping-matrix.md`): break each direction into its assumptions and rate them on importance × evidence. That decides between committing and testing.

The method is exchangeable based on needs: if the company already works with another discovery framework, use that one in steps 2 to 4 instead. The steps themselves (open the funnel, draft, commit or test) stay the same.

## Workflow

### 1. Get the Ticket

The input is always a ticket. It can come from any board: customer success, support, sales, product.

- Take the ticket key or link from the argument, or the ticket text if the PM pasted it. If there's neither, ask for the ticket.
- Fetch it via your tracker's integration (Jira: `mcp__atlassian__getJiraIssue`). If no tracker is connected, take the ticket text pasted in chat.
- Extract: the problem, who asked (customer, segment), the requested behavior, acceptance criteria, attachments or screenshots.
- Folder name: `projects/prototypes/[ticket-key]-[short-name]/`; for a pasted ticket without a key, a short slug of its summary.

**Resuming?** If that folder already exists, don't start over. With a `brief.md` in it, read the brief and go to the Feedback Loop. With drafts but no brief, show the drafts again and continue at step 3 or 4.

### 2. Open the Funnel (conversation)

Clarify with the PM how the request could be solved, in conversation, before anything is built.

**Problem: from the request to the opportunity.**
- What's the problem behind the request? The requested solution is one answer, not the only one.
- Who has the problem, how often, and what do they do today instead?
- What would make this a clear win, and what would make it a waste?
- Write the opportunity down in one sentence, from the user's point of view and without a solution in it. If the request hides several problems, name them and pick one with the PM.

**Solutions for that one opportunity.** Propose **three or more clearly different directions**, not three variants of the same idea. For example: the solution as requested, a smaller version that solves most of it, and a different approach to the underlying problem. Keep the creativity wide here; judging comes in step 4.

### 3. Rough Drafts

Build a quick, rough clickable draft per direction, just enough to feel the difference:

- Only the key screen or two and the one interaction that sets the direction apart
- Plain styling, no design system yet, fake data
- Side by side in `projects/prototypes/[ticket-key]-[short-name]/drafts/`, one file per direction
- A direction without a UI of its own (e.g. a process change at the front desk) gets a one-paragraph sketch instead of a screen

Walk the PM through the drafts and discuss them. Revise, merge or drop drafts as the conversation goes; add new ones if a better direction shows up.

### 4. Commit to a Direction

List the critical assumptions of each remaining direction and place them in the Assumption Mapping Matrix. Assumptions the directions share don't decide anything; look at the ones that differ.

You recommend from the matrix; the PM decides.

- **One direction** when the deciding assumptions are foundation (well backed up, or derivable by logic). The PM can also commit despite a leap of faith, e.g. when a test isn't worth it; then the leap of faith goes into the brief as an open risk. Note in one line why it won and why the others lost.
- **Two directions for an A/B test** when a deciding assumption is a leap of faith that depends on how people behave. Reasoning can't settle that; observation can. Name whose behavior each variant tests (the customer who requested it, or their end users) and who in the feedback loop can actually observe it. If nobody in the loop can observe it, a clickable prototype won't settle it: say so and suggest the PM commits with the risk noted, or plans a test in the live product.

Then write the prototype brief and confirm it with the PM:

```
Prototype brief: [TICKET-KEY] [Summary]
- Direction: [chosen direction | A: ... / B: ...]
- User: [who uses it]
- Job: [what they want to get done]
- Core flow: [3 to 6 steps the prototype must make clickable; per variant where they differ]
- Out of scope: [everything that isn't the core flow]
- Decides if: [what feedback would confirm or kill the direction; for A/B, what picks the winner]
- Open risks: [leaps of faith committed to without a test]
```

Save the brief, with the assumption matrix and the reason for the decision, as `projects/prototypes/[ticket-key]-[short-name]/brief.md`. The feedback round later is judged against it.

### 5. Connect the Design System

Use the design system the way the company has it, in this order of preference:

1. **Figma**, via Figma's MCP server. On the relevant frames or components: `get_design_context` (layout and components as code), `get_variable_defs` (tokens: colors, spacing, typography), `get_screenshot` (visual reference). Tool names follow Figma's MCP server docs; check your server's tool list, it differs between the desktop and remote server.
2. **The component library in code**, if the product's front-end repo is accessible.
3. **`config/design-system.md`**, filled in once per company.

Say which source you used. If none is available or filled in, ask once where the design system lives. If the company has none, build in neutral plain styling (as in the drafts) and say so in the hand-over; don't invent a brand look.

### 6. Build

Build an interactive, clickable prototype of the core flow (two, for an A/B test, with the same data and the same flow wherever the variants don't differ):

- **Playable end to end:** every step of the core flow is clickable, and state changes are visible (e.g. save → the item appears in the list).
- **Realistic fake data:** plausible names, numbers and content. The requesting customer's company name may appear, since the prototype goes back to them; data about people (guests, users, contacts) is always fake.
- **No backend, no auth:** state lives in the page.
- **Out-of-scope elements** are left out, or shown inactive with a "not in prototype" hint where their absence would confuse.
- **Stack:** the company's front-end stack if `config/design-system.md` names one (unfilled placeholders don't count) or the design source from step 5 implies one; otherwise a single self-contained HTML file (no build step, opens in any browser, easy to hand over).
- **Location:** `projects/prototypes/[ticket-key]-[short-name]/` (variants as `a/` and `b/`)

### 7. Verify

Open the prototype in a browser (for a single HTML file, open the file directly; for a framework stack, run its dev server) and click through the whole core flow yourself. Take a screenshot of each step to check it; the screenshots are for your own check, not part of the hand-over. Fix any dead click or broken state before handing it over.

### 8. Hand Over

```
✅ Prototype ready: [TICKET-KEY] [Summary]

🧭 Direction: [chosen, and why] | A/B: [what each variant tests, and whose behavior]
⚖️ Decides if: [from the brief]
▶ How to play it: [start screen] → [step] → [step] → [result]
📐 Design source: [Figma file / component library / design-system.md]
🚫 Not in the prototype: [list]
📁 Files: projects/prototypes/[folder]/ (drafts in drafts/)
```

If the PM wants a shareable link, deploy only the prototype folder (e.g. run `vercel` from inside it), as a separate and deliberate step. Don't run `/deploy` from the toolkit root: as written it ships the whole working directory.

## Feedback Loop (manual, by design)

Validation with the customer happens outside this command. The PM hands the prototype (or both variants) to customer success, or whoever owns the customer relationship. They check it with the customer and bring the feedback back, and the PM works the feedback in by hand. When the PM brings feedback here, compare it with "Decides if" in `brief.md`, then:
- **Direction holds:** make focused changes on request (no rewrites), re-verify the core flow, hand over again.
- **A/B has a winner:** keep the winner, move the other variant to `projects/prototypes/[folder]/archive/`, note the result in `brief.md`.
- **Direction fails:** note why in `brief.md` and go back to step 2 with what was learned.

## Rules

- **Diverge before you converge.** No polished build before the direction is committed.
- **One ticket, one prototype** (or one A/B pair). A second idea is a second ticket.
- **Core flow only.** The prototype answers "does this solve the request?", not "is everything designed?".
- **No real personal data,** even if the ticket contains some: replace it with fake data.
- **No production code.** Prototypes live in `projects/prototypes/` and aren't merged into the product.
