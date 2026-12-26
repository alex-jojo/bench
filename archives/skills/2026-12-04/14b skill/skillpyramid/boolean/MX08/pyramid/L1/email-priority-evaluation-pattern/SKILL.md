---
name: email-priority-evaluation-pattern
description: |
  Abstract pattern for evaluating email priority by sequentially checking three conditions (a, b, c) in order, then applying the first matching rule, with default P3 if no conditions apply.
---

# Email Priority Evaluation Pattern

## Purpose
Provide a reusable framework for determining email priority (P0-P3) by sequentially evaluating three conditions (a, b, c) and applying the first matching rule, with P3 as the default if no conditions are met.

## When to Use
When assessing the urgency of an email based on predefined conditions involving service failures, business impact, deadlines, sender role, and explicit urgency requests.

## Inputs / Expected Context
- Email content with potential service failure (a), business impact (b), workaround availability (c), deadline (d), sender role (e), and urgency request (f) indicators.

## Workflow
1. **Check Condition 1**: If a (service failure), b (business impact), and c (no workaround) are all true, assign **P0**.
2. **Check Condition 2**: If any of the following are true:
   - Deadline (d) is stated and triggers a specific rule (e.g., d + e for P1),
   - Executive sender (e) with explicit urgency (f) and other conditions,
   - Business impact (b) with no workaround (c) but no service failure,
   Assign **P1** or **P2** based on specific sub-conditions.
3. **Default to P3**: If none of the above conditions apply, assign **P3**.

## Verification
Confirm that all three conditions (a, b, c) were evaluated in sequence, and the first applicable rule was applied. Ensure the default (P3) is only used when no conditions match.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order (a → b → c).
- The default (P3) applies only when all conditions fail.
- Specific sub-conditions for P1/P2 require explicit combinations of facts (e.g., d + e, b + c).

## Output
A prioritized label (P0-P3) based on the sequential evaluation of conditions and the first matching rule.
