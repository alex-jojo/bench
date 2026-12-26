---
name: MX-mx03-h06
description: |
  Skill Induction for Priority Labeling with Executive Urgency Reuse
---

# Executive Urgency Priority Rule with Deadline Override

## Purpose
Determine P0 priority when a deadline and no workaround exist, or delegate to executive urgency rule for P0.

## When to Use
When either:
- c (no workaround) AND d (deadline) are true, or
- e (executive) AND f (urgency request) are true via reuse

## Inputs / Expected Context
- c (no workaround)
- d (deadline stated)
- e (executive sender)
- f (explicit urgency request)

## Workflow
1. Check if **c (no workaround)** and **d (deadline)** are both true. If yes, assign **P0** immediately.
2. If **c AND d** are false, [reuse skill: executive-urgent-action-p0 | when: e and f | provides: P0 priority].
3. If **e AND f** are false, check **e OR f** for **P1**.
4. If **e OR f** are false, check **d AND e** for **P2**.
5. Default to **P3** if none of the above conditions apply.

## Verification
- Confirm **c AND d** are true for P0, or validate **e AND f** via reuse reference.
- Ensure P0 is assigned only when conditions are met, with no fallback checks after P0.

## Constraints / Guardrails
- **c AND d** takes precedence over all other conditions.
- Reuse reference for **e AND f** must be explicitly called.
- Do not evaluate lower-priority conditions if P0 is already assigned.

## Output
P0, P1, P2, or P3 priority based on condition evaluation.
