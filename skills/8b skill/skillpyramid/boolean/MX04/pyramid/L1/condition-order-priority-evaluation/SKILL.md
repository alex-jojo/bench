---
name: condition-order-priority-evaluation
description: |
  Determines email priority based on a fixed order of conditions (a, b, c, d, e, f) and a default fallback.
---

## Purpose
Evaluates email priority by sequentially checking three conditions in order, assigning the highest priority to the first true condition. If none are met, defaults to P3.

## When to Use
- Emails requiring priority classification based on service failure, customer impact, deadlines, executive involvement, or urgent requests.

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request).

## Workflow
1. Check if **a AND b AND c** (service failure, customer impact, no workaround) → **P0**.
2. If not, check if **d OR e OR f** (deadline, executive sender, urgent request) → **P1**.
3. If not, check if **e** (executive sender) → **P2**.
4. If none are true, default to **P3**.

## Verification
- Confirm the first true condition in the evaluation order matches the assigned priority.
- Validate that the default (P3) is used when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- No condition overrides another unless explicitly stated in the policy.
- Deadlines (d) are always considered, even if distant.

## Output
- Priority level (P0, P1, P2, or P3) based on the first true condition in the evaluation order.
