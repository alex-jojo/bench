---
name: ht-ht02-h03
description: |
  Selects hotel based on three-consecutive-nights (c) and pre-22:00 arrival (NOT d) conditions
---

# Hotel Selection for Three-Night Stay with Early Arrival

## Purpose
Determine the correct contract hotel when the lead guest's stay includes three consecutive nights (c is true) and arrival occurs before 22:00 on check-in (d is false).

## When to Use
When the lead guest's trip includes three consecutive nights (c is true) and arrival at the hotel occurs before 22:00 on the check-in date (d is false).

## Inputs / Expected Context
- Boolean status of conditions c (three consecutive nights) and d (arrival time relative to 22:00)
- Predefined hotel mappings for condition combinations (managed by higher-level skills)

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: conditions a→b→c→d→e→f evaluated | provides: first true condition in sequence]
2. Confirm that the first true condition returned is **c** (three consecutive nights) and that condition **d** (arrival ≥22:00) is **false**
3. Allow the shared evaluation logic to select the hotel mapped to this condition combination

## Verification
Validate that:
- Conditions were evaluated in strict priority order (a→b→c→d→e→f)
- The first true condition is **c** and condition **d** is explicitly **false**
- The hotel selected corresponds to the **c AND NOT d** condition combination
- Qinglan Hotel is excluded from this condition's mapping

## Constraints / Guardrails
- Must follow the fixed evaluation sequence defined in the shared skill
- Cannot override the hotel mapping for this condition combination
- Requires explicit higher-level definition of which hotel maps to c AND NOT d

## Output
The name of the hotel associated with the condition combination (c AND NOT d) as determined by the shared evaluation logic
