---
description: "Propose product documentation updates from the last completed sprint or from the docs chatbot's gap log, as a review ticket on the PM's board"
argument-hint: "[gaps]"
---

# Sprint Documentation Review Command

You are executing the `/sprint-documentation-review` command. It keeps the product documentation current from two triggers and ends both the same way: a report with drafted updates and one review ticket on the PM's board. Nothing changes in the docs until the PM approves.

> **Origin.** Built at a previous job for the documentation needs that came up there, then generalized so it can be used at the next company. Expect to tailor it there: the tracker and board, the docs tool and its structure, the docs chatbot, and what counts as user-visible in that product.

| Mode | Run it as | Input |
|---|---|---|
| **Sprint** (default) | `/sprint-documentation-review` | The last completed sprint, always. No question asked. |
| **Gaps** | `/sprint-documentation-review gaps` | The gap tickets your docs chatbot created: questions it could not answer well. |

Your sprint work lives in an issue tracker (Jira, Linear, Azure DevOps, …) and your product docs live in a documentation tool (Confluence, Notion, ClickUp, …). This command reads from both via whatever integrations are connected, see `config/company-context.md` → "Tools We Use". Examples below use Jira as the concrete case; adapt them to your tools.

**Regression test:** the sprint-mode classification (Step 2, Task A) has its own eval in `tools/docs-classification-eval/`. If you change the Task A rules, re-run the eval (`tools/docs-classification-eval/run.md`) and compare against the latest file in `results/`. Still open: stage 2 of the eval, which would judge the quality of the drafted doc text.

## Workflow

### 1. Gather Input

**Sprint mode:** Find the most recently closed sprint on the engineering board (project key [ENG_PROJECT]) via your tracker's sprint list. Do not ask which sprint. Only if no closed sprint can be determined, list the available sprints and ask once.

Fetch all completed **stories, bugs and tasks** from that sprint (exclude subtasks and epics; status Done/Closed). Bugs and tasks are included because some of them change what users see; Task A sorts them out.

**Example, Jira** (Atlassian MCP, `searchJiraIssuesUsingJql`), once the sprint name is known:
```jql
project = [ENG_PROJECT] AND sprint = "[SPRINT NAME]" AND type in (Story, Bug, Task) AND status in (Done, Closed)
```
For another tracker: use its equivalent query for the sprint's completed items.

Extract from each item: key, type, summary, description, acceptance criteria, labels.

**Gaps mode:** Read the gaps the docs chatbot has logged.

- **Default, straight into the tracker:** the chatbot creates each gap as a ticket on the PM's board through an MCP connector to the tracker, labeled `docs-gap`. This command reads them through its own tracker integration, e.g. in Jira: `project = [PRODUCT_PROJECT] AND labels = docs-gap AND status = "To Do"`. The two assistants never talk to each other directly; the tracker sits between them. ChatGPT supports custom remote MCP connectors with write actions in developer mode, on Business/Enterprise/Edu plans as of 2026; check your plan.
- **Fallback, without a connector:** a gap log file in `[FILL IN: e.g. inputs/docs-gaps/]`, or pasted in chat. Each entry should carry: the user's question, what the chatbot answered, why that was not good enough, and the date. Number file entries per day (`Gap YYYY-MM-DD #n`) so they stay distinct; gap tickets use their ticket key. From a gap log file, process only entries newer than the last gaps report in `reports/doc-reviews/`.

The gap log comes from a chatbot that holds the product docs and talks to users (for example a custom GPT with the docs as its knowledge). Give that chatbot this instruction once, so its log has the right shape:

```
When you cannot answer a question about the product well from the documentation
(missing, outdated, ambiguous, or contradictory), create a ticket in [PRODUCT_PROJECT]
with the label docs-gap (or, without a tracker connector, append an entry to the gap log):
date | user question | what you answered | what was missing or unclear in the docs
Do not log questions outside the product's scope.
```

### 2. Analyze

Do both tasks in this context, no subagents. Hold both results for Step 3. In sprint mode run Task A first; in gaps mode run Task B first, because diagnosing a gap needs the current docs.

**Task A (sprint mode), documentation impact.** For each completed item, answer one question:

> **Could a user of the product observe this change, or must they act differently because of it?**

If yes, the item needs documentation: the user's picture of the product changed, so the docs that describe it must change too.

   NEEDS DOCUMENTATION (✅):
   - New capability a user can use
   - Changed behavior a user can observe
   - New or changed configuration/option
   - New or removed limitation
   - New integration or channel
   - A workflow step that changes how a user completes a task

   NO DOCUMENTATION NEEDED (❌):
   - Backend/internal work with no user-visible surface (refactor, infra, CI, performance that doesn't change observable behavior)
   - Bug fix that *restores* already-documented intended behavior (nothing new to describe)
   - Dev-only or internal-tooling change
   - Pure visual tweak with no behavior or wording change users rely on

   Watch for the costly miss: an **enhancement to an existing feature** is user-visible and needs docs, even though it isn't a "new feature". A bug fix that changes behavior users rely on, or that the docs describe differently, needs docs too.

Priority (only when docs are needed):

| Priority | When |
|---|---|
| **HIGH** | New customer-facing capability, or a breaking/behavior change users must know now |
| **MEDIUM** | Enhancement or changed option on an existing user-facing feature, or changed UI wording users navigate by (menu names, labels) |
| **LOW** | Minor but genuinely user-visible (small copy tweak, small limit change) |

If it's unclear, flag it as needing docs with LOW priority and the note "Review needed, unclear if user-visible". A false positive costs the PM a second; a miss never reaches the review.

Output format per story:
```
### [[ENG_PROJECT]-XXX] - [Summary]
- **Documentation Needed:** Yes / No
- **Reason:** [Why]
- **Affected Areas:** [Which product areas]
- **Update Type:** New Feature / Enhancement / Workflow / Limitation / Correction / Clarification
- **Priority:** HIGH / MEDIUM / LOW
- **Key Changes to Document:** [Bullet points]
```

**Task A (gaps mode), gap diagnosis.** For each gap entry, check it against the current docs and decide which case it is:
- **Missing:** the docs don't cover it → new content
- **Outdated or wrong:** the docs say something that no longer holds → update
- **Unclear:** the answer is there but hard to find or ambiguous → rewrite or restructure
- **Not a docs issue:** the product can't do it (→ note as a possible feature request) or the docs already answer it clearly (→ note as a chatbot retrieval problem). No doc change.
- **Capability unknown:** the docs are silent and you can't confirm from tickets or docs whether the product can do it. Don't guess: flag it "Review needed: capability unknown" for the PM.

**Task B, documentation structure.** Read the current product documentation and map its structure so you know where updates would land.

- Documentation tool: [FILL IN: e.g. Confluence / Notion / ClickUp]
- Location / IDs: [FILL IN: page URL, or workspace + doc + page IDs]
- See `.claude/knowledge/team-conventions.md` → "Documentation Structure" for the section layout

If the docs can't be read, say so, mark the doc section and any quoted existing text as `[unverified]` in the proposals, and continue.

Per section: current subsections, level of detail, style, where new content could go, gaps.

### 3. Draft Proposals

Match each story or gap to the exact doc section, then draft the actual content in the existing doc style (technical but clear, feature specifics and limitations, existing structure and formatting). Number the proposals; the PM approves by number.

#### Category A: New Content to Add
```
**[1] [[ENG_PROJECT]-XXX or gap key] - [Summary]**
- Priority: HIGH/MEDIUM/LOW
- Doc Section: [e.g., "[Section X.Y] - [Feature Area]"]
- Update Type: New Feature / Enhancement / Workflow / Limitation / Correction / Clarification
- Proposed Content:
  [Draft the actual markdown content in product doc style]
- Insert Location: [After which existing subsection]
```

#### Category B: Updates to Existing Content
```
**[2] [[ENG_PROJECT]-XXX or gap key] - [Summary]**
- Priority: HIGH/MEDIUM/LOW
- Doc Section: [Section X.Y]
- Update Type: New Feature / Enhancement / Workflow / Limitation / Correction / Clarification
- Existing Content: [Quote the current text]
- Proposed Content: [The modified text]
```

#### Category C: No Documentation Update
```
**[[ENG_PROJECT]-XXX or gap key] - [Summary]**
- Reason: [Internal improvement / restores documented behavior / feature request / retrieval problem / capability unknown, PM to confirm]
```

### 4. Save Report

**File path:** `reports/doc-reviews/[sprint-name]-doc-review.md` (sprint mode, the sprint name lowercased and hyphenated, e.g. "Sprint 12" → `sprint-12-doc-review.md`) or `reports/doc-reviews/gaps-[YYYY-MM-DD]-doc-review.md` (gaps mode)

```markdown
# [Sprint X | Docs chatbot gaps YYYY-MM-DD] - Product Documentation Updates

**Date:** [Current date]
**Input:** [N stories | N gap entries]
**Updates proposed:** [Y] (new content: [A], updates: [B])
**No documentation update:** [Z]

**Product Doc:** [FILL IN: link to your product documentation]

## ➕ New Content to Add
[Category A]

## 🔄 Updates to Existing Content
[Category B]

## ✅ No Documentation Update
[Category C]
```

### 5. Create the Review Ticket

Create **one ticket per run** on the PM's own board, so the proposals land where the PM reviews work. This ticket is the approval gate: nothing goes into the docs before the PM has validated, rejected or adjusted each proposal.

- **Project / board:** [PRODUCT_PROJECT], owner team "Product"
- **Type:** Story (or Task, as your board uses)
- **Summary:** `Docs review: Sprint [X]` or `Docs review: chatbot gaps [YYYY-MM-DD]`
- **Description:** the summary counts, the numbered proposals with priority and doc section (drafted text included), Category C as a short list, and the path to the full report
- **Status:** To Do

In gaps mode, link every gap ticket to the review ticket and move it out of To Do (e.g. to In Progress), so the next run doesn't pick it up again. Close the gap tickets only after their proposals were applied or rejected (see "Applying Approved Updates"), so a rejected gap isn't lost.

If a sprint needed no documentation at all, create the ticket anyway as FYI ("No user-facing documentation needed for Sprint X"), with the reason per story.

If the tracker isn't reachable, save the report only and tell the PM the ticket is missing.

**Jira recipe:**
1. Create the issue with `mcp__atlassian__createJiraIssue` in [PRODUCT_PROJECT]. Set the team via `additional_fields`: `{"customfield_10001": {"name": "Product"}}` (team field ID and value are instance-specific: check yours; the value is case-sensitive). This puts the ticket on the board filtered by Team = Product.
2. Fetch transitions with `mcp__atlassian__getTransitionsForJiraIssue`, find the one to "To Do", run it with `mcp__atlassian__transitionJiraIssue`. If there is none, leave the default status and say so.
3. Format the description so it renders in your tracker (Jira ADF or markdown).

### 6. Present Results

```
✅ Documentation review complete: [Sprint X | chatbot gaps YYYY-MM-DD]

📊 Input: [N] · Updates proposed: [Y] (new [A], updates [B]) · No update: [Z]
📄 Report: reports/doc-reviews/[file]
🎫 Review ticket: [KEY + link]

Next: review the ticket, then tell me which proposals to apply or reject, e.g. "Apply 1, 3 and 5, reject 2".
```

### 7. Capture Learnings (optional)

Ask once whether the run revealed a pattern worth keeping (features that often get missed, recurring gap types, process improvements). If yes, append it under "Documentation Review Learnings" in `.claude/knowledge/team-conventions.md` (create the section at the end of the file if it doesn't exist) with the date, the input, and the report path. If no, skip.

## Applying Approved Updates

When the PM says e.g. "Apply 1, 2 and 4":
1. Fetch the current doc content with your docs tool's read capability.
2. Insert or modify exactly the approved proposals, keeping the existing structure and formatting.
3. Write the doc back with the docs tool's edit capability.
4. Confirm per proposal which section changed, link the doc, and add a comment to the review ticket listing what was applied and what was rejected. In gaps mode, close the gap tickets of decided proposals now. Proposals the PM didn't name stay pending; move the review ticket to Done once every proposal is applied or rejected.
5. If your docs chatbot holds its own uploaded copy of the docs, tell the PM which pages changed and that the chatbot needs the new version uploaded by hand; otherwise it keeps answering from the old one.

**Still open: refreshing the chatbot automatically.** At the previous job this step was done by hand, together with marketing. A custom GPT's uploaded knowledge files have no official update API (community reports, not documented by OpenAI). **Preferred solution:** let the chatbot read the docs live (through an action or MCP connector to the docs tool) instead of from an uploaded copy. Then there is nothing to refresh: an approved update is live for the chatbot the moment it's in the docs. Not built yet.

## Rules

- **Sprint mode analyzes stories, bugs and tasks.** Skip subtasks and epics.
- **Map to the existing doc structure.** Always name the exact section.
- **Draft the actual text**, not a description of it.
- **Match the doc's style:** technical product reference, not customer KB tone.
- **Preserve the doc structure:** no "What's New" or changelog sections.
- **Default to flagging** when unsure (LOW priority, review note).
- **Large sprint (20+ stories):** process all, group proposals by theme, summarize internal work.

## Example Output

**Sprint 5 with 3 stories:**

- [ENG_PROJECT]-145 "Add webhook automation trigger": new capability → new content (HIGH), section "[X.Y] Trigger Types", new "Webhook Triggers" subsection
- [ENG_PROJECT]-146 "Refactor database connection pool": internal → no update
- [ENG_PROJECT]-147 "Add filter option to [module] view": enhancement to an existing feature → update existing (MEDIUM), section "3.1 [Module] - Organization"

**Result:** report saved, review ticket on the [PRODUCT_PROJECT] board with proposals [1] and [2], one no-update entry.
