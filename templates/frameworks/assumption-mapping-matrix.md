# Assumption Mapping Matrix, Importance × Evidence

A framework for deciding which assumptions deserve testing effort first and which can stay
unvalidated for now. From lean startup practice (Ash Maurya, David Bland, "Testing Business
Ideas"), set up here for use in the PM toolkit.

**Without this tool:** either you treat every assumption as equally uncertain and validate
everything at length (analysis paralysis), or you trust everything equally (building blindly on
untested bets). Both break. The tool decides where trust is justified and where it isn't.

---

## The two axes

- **Importance:** How much breaks if this assumption is wrong?
- **Evidence:** How well is the assumption already backed up (data, logic, past experience)?

## The four quadrants

| | Low evidence | High evidence |
|---|---|---|
| **High importance** | **Leap of faith, test first.** The riskiest, most expensive source of failure. Build the cheapest, fastest test for it before building further. | **Foundation, build on it.** Backed up well enough to build on with confidence, without re-validating it all the time. |
| **Low importance** | **Watch, don't test now.** Testing effort isn't worth it right now; keep an eye on it in case its importance changes later. | **Ignore.** Neither risk nor a need to test; not worth attention. |

## Test: can the assumption be reasoned from first principles, or is it leap-of-faith territory?

Does the assumption still hold if you think away the other elements involved?
- **Yes** → structural, often derivable by logic; first-principles reasoning works (example:
  "the user is more fundamental than any single interaction or channel" holds regardless of
  process or channel).
- **It depends on human behavior** (who pays, who uses it, who prefers what) → leap-of-faith
  territory, however clear the logic seems. Only observing real people settles it, not reasoning.

---

## Example (illustrative, not a live analysis)

| Assumption | Importance | Evidence | Quadrant | Type |
|---|---|---|---|---|
| The user is the fundamental unit, not the single interaction or channel | High | High (derived by logic, passes the "still holds without the others" test) | Foundation | First principles |
| Users complete a self-service onboarding on their own, without setup by support | High | Low (never tested) | Leap of faith | Behavioral assumption |
| A new content channel attracts the right audience | High | Medium (early signals, still open) | Leap of faith → moves toward foundation depending on results | Behavioral assumption |

---

## How to use it when it gets concrete

1. List all assumptions relevant to the decision at hand.
2. Rate each on importance and evidence (rough is fine, no false precision).
3. Place them in the grid.
4. Put testing effort only into the top-left quadrant (leap of faith). Everything else: build,
   watch, or ignore, depending on the quadrant.
