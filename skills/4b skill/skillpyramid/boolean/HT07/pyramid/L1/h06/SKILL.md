---
name: HT-ht07-h06
description: |
  Determines Songting Hotel when the lead guest's final intercity leg is a train (condition b is true), delegating to the shared condition evaluation logic.
---

# HT-ht07-h06 - Train Arrival Rule

## Purpose
Selects Songting Hotel when the lead guest's final intercity leg is a train (condition b is true), leveraging the shared condition evaluation logic.

## When to Use
When condition b (train arrival) is true and no higher-priority conditions override this rule.

## Inputs / Expected Context
- Condition b: Final intercity leg is a train
- Other conditions (a, c, d, e, f) are evaluated in order but not overriding this rule

## Workflow
1. Check if condition b is true (train arrival)
2. If true, [reuse skill: hotel-selection-condition-evaluation | when: condition b is true | provides: hotel selection based on conditions a-f]
3. If false, defer to subsequent conditions or default

## Verification
- Confirm final intercity leg is a train
- Ensure no higher-priority conditions (a, c, d, e, f) are true
- Validate hotel selection matches the first true condition or default

## Constraints / Guardrails
- Only applicable when condition b is true and not overridden by other conditions
- Preserves original condition evaluation order for conditions a-f
- Does not conflict with other condition-based hotel selections

## Output
"Songting Hotel" if condition b is true and no higher-priority conditions override, or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false.
