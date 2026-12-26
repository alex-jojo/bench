---
name: HT-ht09-h08
description: |
  **Provisional Skill for Instance H08** with condition evaluation delegated to shared logic
---

# Provisional Skill for Instance H08

## Purpose
Determine the correct hotel selection by evaluating conditions in sequence using a shared evaluation logic, then applying the corresponding hotel rule.

## When to Use
When processing a hotel selection task with conditions a, e AND d, b, c, and default, where the evaluation order must be strictly followed.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to conditions (not explicitly defined here)
- Access to the shared condition evaluation skill

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation needed | provides: first true condition identifier]
2. Interpret the result from the shared skill to determine which hotel rule applies
3. If the result indicates "c" (≥3 consecutive nights) is true and other conditions are false, apply the default hotel selection rule
4. Verify that "Yunbo Hotel" is excluded under these conditions

## Verification
Confirm that the shared skill correctly identifies the first true condition in the sequence [a, e AND d, b, c, default] and that the hotel rule for condition "c" excludes "Yunbo Hotel" when applicable.

## Constraints / Guardrails
- Requires the shared condition evaluation skill to be available
- Assumes hotel rules are externally defined and mapped to condition identifiers
- Does not handle hotel selection directly, only condition evaluation and rule application

## Output
Hotel selection outcome based on the first true condition identified by the shared evaluation logic
