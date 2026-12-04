---
name: HT-ht12-h03
description: |
  Determine hotel selection based on condition b (train as final leg) using standardized evaluation workflow.
---

# Hotel Selection via Train Travel Condition

## Purpose
Delegate hotel selection to the standardized condition evaluation process, with a specific mapping where condition b (train as final leg) corresponds to Songting Hotel.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true), and other conditions (a, c, d, e, f) are false.

## Inputs / Expected Context
- Boolean values for conditions a-f (early meeting, train travel, 3+ nights, late arrival, first visit, group travel)
- Predefined condition-to-hotel mapping: { "b": "Songting Hotel" }
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: conditions a-f are evaluated | provides: hotel label based on first true condition]
2. The standardized evaluation process checks conditions a→b→c→d→e→f in sequence, using the predefined mapping that condition b maps to Songting Hotel.
3. If condition b is the first true condition, Songting Hotel is selected; otherwise, the default hotel is used.

## Verification
Confirm that the standardized evaluation process correctly identifies condition b as the trigger for Songting Hotel when no higher-priority conditions (a, c, d, e, f) are true.

## Constraints / Guardrails
- This skill assumes the predefined mapping { "b": "Songting Hotel" } is active for this instance
- Does not override the standardized evaluation order or other condition mappings
- Default hotel is only used when all conditions are false

## Output
Hotel label "Songting Hotel" if condition b is the first true condition, or the default hotel if all conditions are false.
