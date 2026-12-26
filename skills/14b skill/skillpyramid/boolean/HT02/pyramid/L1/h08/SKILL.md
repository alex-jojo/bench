---
name: ht-ht02-h08
description: |
  Determine hotel selection when f = true and all other conditions are false
---

# Hotel Selection for Group Travel (f = true)

## Purpose
Delegate hotel selection logic to the core condition evaluation framework when the trip involves at least two people (f = true) and all other conditions (a-e) are false.

## When to Use
When the lead guest's trip includes at least two people (f = true) and no other conditions (a-e) are met, requiring fallback to the default hotel selection rule.

## Inputs / Expected Context
- Boolean status of conditions a-e (all false)
- f = true (group size ≥ 2)
- Predefined hotel mappings for conditions (managed by higher-level skills)

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: condition evaluation needed | provides: first true condition in a→b→c→d→e→f sequence]
2. Input the boolean status of conditions a-e as false and f as true
3. The core evaluation framework will return condition 'f' as the first true condition
4. Use higher-level hotel mappings to select the hotel corresponding to condition 'f'

## Verification
Confirm that the core condition evaluation framework was triggered with a-e = false and f = true, and that the output condition is 'f'. Verify the hotel selected matches the default rule for condition 'f' (excluding Songting Hotel).

## Constraints / Guardrails
- Only applicable when a-e are explicitly false and f is true
- Hotel mapping rules for default selection must be defined in higher-level skills
- Do not manually override the core evaluation framework's output

## Output
The hotel selected by higher-level mappings based on the core evaluation framework's return of condition 'f'
