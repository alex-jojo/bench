---
name: ht-ht12-h11
description: |
  Select Qinglan Hotel when condition a (early meeting) is true using standardized condition evaluation.
---

# Hotel Selection for Early Meeting Scenario

## Purpose
Determine the contract hotel by triggering standardized condition evaluation logic with a direct mapping from condition a to Qinglan Hotel.

## When to Use
When the first meeting on the morning after check-in starts strictly before 09:00 (condition a is true), or during fallback hotel selection processing.

## Inputs / Expected Context
- Boolean values for conditions a-f (early meeting, train travel, 3+ nights, late arrival, first visit, group travel)
- Predefined condition-to-hotel mapping: a → Qinglan Hotel
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]
2. The standardized evaluation logic checks conditions a→b→c→d→e→f in sequence.
3. If condition a is true (meeting before 09:00), the shared logic maps this to Qinglan Hotel.
4. If condition a is false, the shared evaluation continues checking subsequent conditions.
5. If all conditions are false, the default hotel is applied.

## Verification
Confirm the standardized evaluation logic is triggered with the correct a→Qinglan mapping and that fallback logic is preserved when a is false.

## Constraints / Guardrails
- Assumes standardized evaluation logic handles all condition checks in sequence
- Requires explicit a→Qinglan mapping in input context
- Default hotel only applies when all conditions are false

## Output
Hotel label (Qinglan or fallback) determined by standardized evaluation process with a→Qinglan mapping
