---
name: mx-mx02-h16
description: |
  Determines priority based on explicit "no workaround" condition (c) and delegates to shared executive/deadline logic when applicable.
---

# Priority Determinant (No Workaround)

## Purpose
Evaluates email priority when "no workaround is available" (fact **c**) is explicitly stated, overriding other conditions. If fact **c** is absent, delegates to shared executive/deadline priority logic.

## When to Use
- Emails explicitly stating "no workaround is available" (fact **c**)
- Emails where other conditions (e, d, a, b, f) are ambiguous or conflicting

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Explicit mention of "no workaround" (fact **c**)
- Other conditions (a, b, f) as needed

## Workflow
1. **Check for explicit "no workaround" (fact c)**: If true → **P2** (overrides all other conditions)
2. [reuse skill: priority-determinant-e-d | when: e/d | provides: executive/deadline priority]
   - If fact **c** is false, evaluate priority based on executive sender (e) and deadline (d) using shared logic

## Verification
- Confirm **P2** when fact **c** is explicitly stated
- Validate delegation to shared logic when fact **c** is absent

## Constraints / Guardrails
- Prioritizes **fact c** as an absolute override
- Assumes shared logic (priority-determinant-e-d) handles e/d precedence
- Does not handle service failure (a) or customer impact (b) as standalone triggers

## Output
- **P2** if fact **c** is explicitly stated
- Priority level (P0, P1, P2, or P3) from shared logic if fact **c** is absent
