---
name: HT-ht12-h12
description: |
  Select **Songting Hotel** when condition a (early meeting) is true, using standardized condition evaluation logic.
---

# Hotel Selection for HT-ht12-h12

## Purpose
Determine the correct contract hotel for a business trip by delegating condition evaluation to a shared logic component, with a specific mapping where condition a (early meeting) maps to Songting Hotel.

## When to Use
When processing a business trip itinerary for HT-ht12-h12, after verifying all six conditions (a-f) and their truth values.

## Inputs / Expected Context
- Boolean values for conditions a (early meeting), b (train travel), c (3+ nights), d (late arrival), e (first visit), f (group travel)
- Predefined condition-to-hotel mappings for HT-ht12-h12 (specifically: a → Songting Hotel)
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: conditions a-f are evaluated | provides: hotel label based on first true condition]
2. The shared evaluation logic checks conditions a→b→c→d→e→f in sequence and returns the first matching hotel.
3. For HT-ht12-h12, the predefined mapping ensures Songting Hotel is selected when condition a is true.
4. If no conditions are met, the default hotel is applied.

## Verification
Confirm that the shared evaluation logic is used and that Songting Hotel is selected when condition a is true (e.g., meeting at 08:30 as in trajectory H12).

## Constraints / Guardrails
- Assumes predefined mappings for HT-ht12-h12 are correctly configured (a → Songting Hotel)
- Does not handle actual hotel booking or validation of travel details
- Requires all six conditions to be explicitly evaluated in sequence
- Default hotel is only used when all conditions are false

## Output
The hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the first true condition or the default value, with Songting Hotel specifically selected when condition a is true.
