---
name: condition-evaluation-logic
description: |
  Evaluates conditions in sequence and applies the first true condition's promotion
---

# Condition Evaluation Logic

## Purpose
Selects the applicable promotion by sequentially checking conditions and applying the first true condition. This is the foundational logic for all promotion rules.

## When to Use
- When evaluating promotions with ordered conditions
- When conditions must be checked in sequence
- When a default promotion exists for unmet conditions

## Inputs / Expected Context
- Three ordered conditions (each using some of the six facts: a, b, c, d, e, f)
- A default promotion
- The six facts (a, b, c, d, e, f) used exactly once across conditions

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions need sequential evaluation | provides: ordered condition checking]
2. Evaluate the first condition in sequence
3. If true, apply the associated promotion and stop evaluation
4. If false, proceed to the next condition
5. If all conditions are false, apply the default promotion

## Verification
- Confirm the first true condition's promotion is applied
- Validate that conditions are evaluated in the specified order
- Ensure the default promotion is used when all conditions are false

## Constraints / Guardrails
- Conditions must be ordered and evaluated sequentially
- Each of the six facts (a, b, c, d, e, f) must appear exactly once across conditions
- The default promotion is only used when all conditions are false
- Condition syntax must use one or more positive facts joined by AND/OR

## Output
The promotion selected by the first true condition or the default promotion
