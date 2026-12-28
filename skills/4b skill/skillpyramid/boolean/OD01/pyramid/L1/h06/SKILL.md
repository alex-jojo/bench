---
name: OD-od01-h06
description: |
  Applies default "No promotion" when none of the three conditions are met. Delegates to the double-points-first-order-app skill if applicable.
---

# Default No Promotion Rule

## Purpose
Applies the default "No promotion" when none of the three conditions are met. Delegates to the double-points-first-order-app skill if applicable.

## When to Use
When none of the three conditions (a, c, or e) are met, and the order does not satisfy any of the three conditions.

## Inputs / Expected Context
- a: First order (true/false)
- c: Order placed via app (true/false)
- e: Order includes a store-brand item (true/false)
- f: Order placed on Saturday or Sunday (true/false)

## Workflow
1. Check if the order meets any of the three conditions (a, c, e, or f).
2. If none are met, apply "No promotion".
3. If any condition is met, delegate to the appropriate promotion rule (e.g., double-points-first-order-app).

## Verification
Confirm the promotion by checking the order's conditions (a, c, e, f) and ensuring the default is applied when none are satisfied.

## Constraints / Guardrails
- Only applies when none of the three conditions are met.
- Delegates to the double-points-first-order-app skill when applicable.
- Assumes the order context includes the a, c, e, and f facts.

## Output
"Double points" promotion applied when a first order is placed via the app. Otherwise, "No promotion".
