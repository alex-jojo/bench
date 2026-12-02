---
name: od-od06-h16
description: |
  Applies promotion rules for a specific condition set where none of the three conditions are met, defaulting to "No promotion"
---

# Promotion Rule for H16 Scenario

## Purpose
Applies promotion rules for a specific condition set where none of the three conditions are met, defaulting to "No promotion"

## When to Use
- When evaluating an order that meets none of the three specific conditions
- When the customer is a member (b true) but the order is not first (a false)
- When the order is not placed via app (c false) and subtotal is below 200 (d false)

## Inputs / Expected Context
- a: false (not first order)
- b: true (member)
- c: false (website order)
- d: false (subtotal < 200)
- e: unknown
- f: unknown
- Default promotion: "No promotion"

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions are (a AND b), (c AND e), (f AND d) | provides: sequential condition checking]
2. Verify all three conditions are false
3. Apply default promotion "No promotion"

## Verification
- Confirm all three conditions (a AND b, c AND e, f AND d) are false
- Validate the default promotion "No promotion" is applied
- Ensure the reuse reference to condition-evaluation-logic is correctly implemented

## Constraints / Guardrails
- Conditions must be evaluated in the specified order
- All six facts (a, b, c, d, e, f) must be used exactly once across conditions
- Default promotion only applies when all conditions are false
- Conditions must follow the syntax: one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or the default promotion "No promotion"
