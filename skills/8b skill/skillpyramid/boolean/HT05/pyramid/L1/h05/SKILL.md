---
name: ht-ht05-h05
description: |
  Selects Hechuan Hotel when conditions b (train arrival) and e (first visit) are true, using the standardized condition evaluation process.
---

# HT-ht05-h05: Hechuan Hotel Selection

## Purpose
Selects Hechuan Hotel when the lead guest arrives via a train (b = true) and it is their first visit to the destination, using the standardized condition evaluation process.

## When to Use
When evaluating hotel selection for a trip where the lead guest arrives by train and it is their first visit to the destination.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f to evaluate in sequence.
- A default hotel option (Songting Hotel) for when all conditions are false.

## Workflow
[reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: first true condition's hotel mapping]
If the first true condition is **b** (train arrival) or **e** (first visit), select **Hechuan Hotel**. If no conditions are met, default to **Songting Hotel**.

## Verification
Confirm that the condition evaluation process correctly identifies **b** or **e** as the first true condition and maps to **Hechuan Hotel**. Validate the default fallback to **Songting Hotel** when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the order a → b → c → d → e → f.
- The first true condition determines the selection; no overrides are allowed.
- The default hotel is only used if all conditions are false.

## Output
The selected hotel based on the first true condition or the default option (Hechuan Hotel for b/e, Songting Hotel otherwise).
