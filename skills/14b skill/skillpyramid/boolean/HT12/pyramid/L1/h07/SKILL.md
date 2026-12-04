---
name: ht-ht12-h07
description: |
  Evaluate conditions for H07 hotel selection using standardized logic
---

# Evaluate Conditions for H07 Hotel Selection

## Purpose
Determine the correct contract hotel for instance H07 by evaluating conditions a-f in sequence using the standardized condition evaluation framework and applying instance-specific condition-to-hotel mappings.

## When to Use
When processing the H07 business trip itinerary with known condition truth values and predefined hotel mappings for this instance.

## Inputs / Expected Context
- Boolean values for conditions a (early meeting), b (train travel), c (3+ nights), d (late arrival), e (first visit), f (group travel)
- Instance-specific condition-to-hotel mappings for H07
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: evaluating hotel selection | provides: hotel label based on condition order]
   - Pass conditions a-f truth values, H07-specific condition-to-hotel mappings, and default hotel label as inputs
2. Use the returned hotel label from the standardized evaluation process

## Verification
Confirm that the evaluation followed the strict a→b→c→d→e→f order, stopped at the first true condition, and applied the correct H07-specific hotel mapping for that condition. Validate that the final hotel label matches the instance's expected outcome.

## Constraints / Guardrails
- Requires explicit H07 condition-to-hotel mappings in context
- Assumes condition truth values are accurately evaluated
- Does not handle actual travel validation or booking
- Default hotel is only used when all conditions are false

## Output
The hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the first true condition in sequence and H07-specific mapping rules
