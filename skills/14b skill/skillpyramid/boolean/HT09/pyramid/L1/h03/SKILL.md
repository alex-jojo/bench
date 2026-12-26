---
name: HT-ht09-h03
description: |
  Skill Induction for Hotel Selection using shared condition evaluation
---

# Skill Induction for Hotel Selection

## Purpose
Identify the correct hotel by evaluating conditions in a specific order, delegating the evaluation logic to a shared atomic skill.

## When to Use
When selecting a hotel based on ordered logical conditions (a, e AND d, b, c, etc.) that must be evaluated sequentially.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to conditions

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation needed | provides: first true condition identifier]
2. Map the identified condition to the corresponding hotel selection rule
3. Return the selected hotel based on the condition mapping

## Verification
Confirm that the shared skill is called with the complete condition set (a-f) and that the first true condition identifier is correctly used to select the hotel.

## Constraints / Guardrails
- Evaluation order must be strictly followed via the shared skill
- Does not reimplement condition evaluation logic
- Requires explicit hotel mapping rules for each condition

## Output
The selected hotel based on the first true condition identified by the shared evaluation skill
