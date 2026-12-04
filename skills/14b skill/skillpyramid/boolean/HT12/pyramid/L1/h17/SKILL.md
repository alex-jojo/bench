---
name: HT-ht12-h17
description: |
  Skill for Future Cases with Condition Evaluation Reuse
---

# Skill for Future Cases with Condition Evaluation Reuse

## Purpose
Handle business trip hotel selection by using standardized condition evaluation logic and prioritizing condition `d` (late arrival) over `a` (early meeting) when both are true, while ensuring the correct hotel is not Songting Hotel.

## When to Use
When evaluating a business trip itinerary where both condition `d` (arrival after 22:00) and condition `a` (early meeting) are true, and the correct hotel must not be Songting Hotel.

## Inputs / Expected Context
- Boolean values for conditions a-f
- Predefined condition-to-hotel mappings (specific to this instance)
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: conditions a-f are evaluated in sequence | provides: hotel label based on first true condition]
2. If condition `d` (arrival after 22:00) is true and condition `a` (early meeting) is also true, prioritize `d`'s mapped hotel over `a`'s mapping.
3. If all conditions are false, apply the default hotel label.

## Verification
Confirm that the evaluation follows the strict order a→b→c→d→e→f but overrides with `d`'s result when both `d` and `a` are true. Validate that the selected hotel matches the predefined mapping for `d` in such cases and is never Songting Hotel.

## Constraints / Guardrails
- This skill assumes condition-to-hotel mappings are defined separately for this instance
- Overrides standard evaluation order only for the specific `a` and `d` conflict
- Requires all six conditions to be explicitly evaluated in sequence

## Output
The hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the first true condition, with `d` prioritized over `a` when both are true, or the default value.
