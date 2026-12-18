---
name: ht-ht09-h06
description: |
  Hotel selection for specific condition combinations using shared condition evaluation logic
---

# Hotel Selection for Condition Combinations

## Purpose
Selects a hotel based on specific condition combinations by reusing shared condition evaluation logic.

## When to Use
When evaluating conditions a, b, c in sequence for hotel selection with specific mapping rules.

## Inputs / Expected Context
- Conditions a, b, c (boolean flags)
- Hotel mapping rules for each condition
- Reuse of shared condition evaluation logic from condition-to-hotel-selector

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: conditions a, b, c | provides: sequential condition evaluation]
2. Use the selected hotel from the shared logic for this specific case
3. Apply any additional task-specific rules if required

## Verification
Confirm the selected hotel matches the shared logic's output and meets task-specific requirements.

## Constraints / Guardrails
- Must use the shared condition-to-hotel-selector logic for condition evaluation
- Task-specific rules may override the shared selection if needed
- Conditions must be evaluated in the strict order: a → b → c

## Output
The hotel selected based on the shared condition evaluation and task-specific rules
