---
name: HT-ht11-h17
description: |
  Skill Induction with condition evaluation order delegation
---

# Skill Induction: Hotel Selection with Condition Evaluation

## Purpose
Determine the correct hotel based on trip conditions using a standardized evaluation sequence.

## When to Use
When selecting a hotel for a business trip with conditions a, b, c, d, e, f, and the first true condition dictates the selection.

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Hotel selection criteria based on condition evaluation
- Lead guest's travel details and trip configuration

## Workflow
1. [reuse skill: condition-evaluation-order | when: evaluating conditions | provides: strict a→b→c sequence]
2. Check if condition `a` (meeting before 09:00) is true
3. If `a` is false, check condition `b` (train intercity arrival)
4. If `b` is false, check condition `c` (three consecutive nights)
5. If all three are false, use the default hotel selection
6. Apply specific hotel selection logic based on the first true condition

## Verification
Confirm the hotel selection aligns with the first true condition in the evaluation sequence, as enforced by the shared condition-evaluation-order skill.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c) as defined by the shared skill
- No condition can override the evaluation sequence
- Default selection only applies when all three conditions are false
- Must follow the standardized evaluation order from condition-evaluation-order

## Output
The hotel selected based on the first true condition in the evaluation sequence, excluding invalid options when conditions are met
