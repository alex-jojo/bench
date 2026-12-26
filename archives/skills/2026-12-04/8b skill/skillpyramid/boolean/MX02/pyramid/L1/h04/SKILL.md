---
name: mx-mx02-h04
description: |
  Evaluates email priority using executive sender (e) and deadline (d) as primary determinants, delegating priority logic to a shared component.
---

# Email Priority Evaluation (Executive/Deadline)

## Purpose
Determines email priority by prioritizing executive senders (e) and deadlines (d) over other conditions, following the shared priority logic.

## When to Use
- Emails with an executive sender (e) or deadline (d)
- When other conditions (a, b, c, f) are ambiguous or conflicting

## Inputs / Expected Context
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
1. [reuse skill: priority-determinant-e-d | when: e or d | provides: P0-P3 based on e/d]
2. If priority is P0, P1, or P2 from step 1 → use that priority
3. Else, check service failure (a) and customer impact (b): if both true → P0
4. Else, check no workaround (c): if true → P2
5. Default → P3

## Verification
- Confirm priority aligns with executive sender (e) or deadline (d) presence
- Validate overrides of other conditions (a, b, c, f) when applicable

## Constraints / Guardrails
- Prioritizes e/d over other conditions in the evaluation order
- Assumes e/d are evaluated before other conditions in the priority logic
- Does not handle service failure (a) or customer impact (b) as standalone triggers

## Output
- Priority level (P0, P1, P2, or P3) based on executive sender (e) and deadline (d) presence
