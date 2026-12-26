---
name: od-od06-h11
description: |
  Applies "Double points" promotion using shared condition-evaluation logic
---

# Double Points Promotion Rule

## Purpose
Applies the "Double points" promotion when specific customer and order conditions are met, using shared condition-evaluation logic.

## When to Use
- When evaluating promotions for first-time members
- When conditions must be checked in sequence
- When "Double points" is the target promotion

## Inputs / Expected Context
- Three ordered conditions: (a AND b), f, d
- Default promotion: "No promotion"
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
[reuse skill: condition-evaluation-logic | when: evaluating promotion conditions | provides: first-true-condition promotion]
1. Evaluate conditions in sequence: (a AND b) → f → d
2. Apply "Double points" if (a AND b) is true
3. If all conditions are false, apply default "No promotion"

## Verification
- Confirm "Double points" is applied when (a AND b) is true
- Validate conditions are evaluated in the specified order
- Ensure default promotion is used when all conditions are false

## Constraints / Guardrails
- Conditions must follow the specified order
- Each of the six facts (a, b, c, d, e, f) must appear exactly once across conditions
- The default promotion is only used when all conditions are false
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or "No promotion" as default
