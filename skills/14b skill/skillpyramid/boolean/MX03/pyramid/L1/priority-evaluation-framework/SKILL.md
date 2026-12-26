---
name: priority-evaluation-framework
description: |
  Evaluate email priority using a three-tiered condition evaluation order: (1) Service failure + business impact → P0; (2) No workaround + deadline → P1; (3) Executive sender or urgent request → P2; default to P3.
---

# Priority Evaluation Framework

## Purpose
Provide a structured approach to determine email priority levels (P0-P3) based on a hierarchical evaluation of conditions.

## When to Use
When assessing the urgency of emails for task prioritization, following organizational policy rules that prioritize service failures, deadlines, and executive/urgent requests in a specific order.

## Inputs / Expected Context
- Observations about the email content: service failure (a), business impact (b), workaround availability (c), deadline (d), sender role (e), and urgency request (f).

## Workflow
1. **Condition 1 (P0)**: Check if service failure (a) AND business impact (b) are both true. If yes, assign **P0**.
2. **Condition 2 (P1)**: If Condition 1 is false, check if no workaround (c) AND deadline (d) are both true. If yes, assign **P1**.
3. **Condition 3 (P2)**: If Conditions 1-2 are false, check if sender is executive (e) OR explicit urgency request (f) is true. If yes, assign **P2**.
4. **Default (P3)**: If none of the above conditions are met, assign **P3**.

## Verification
- Confirm strict evaluation order: Condition 1 → Condition 2 → Condition 3.
- Ensure P0 overrides P1 and P2, and P1 overrides P2.
- Validate P3 is assigned only when all three conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order; later conditions do not override earlier ones.
- A deadline (d) alone does not trigger P1 unless paired with no workaround (c).
- Executive sender (e) or urgency request (f) alone triggers P2 only if Conditions 1 and 2 are false.

## Output
Assigned priority level (P0, P1, P2, or P3) based on the ordered condition checks.
