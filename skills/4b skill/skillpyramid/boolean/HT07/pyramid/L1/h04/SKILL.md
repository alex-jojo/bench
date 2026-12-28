---
name: HT-ht07-h04
description: |
  Applies the hotel-selection-condition-evaluation skill when condition a is true, ensuring condition-based hotel selection follows the shared logic.
---

# HT-ht07-h04: Meeting Time Hotel Selection

## Purpose
Triggers the shared hotel selection process when condition a is true, ensuring condition-based hotel selection adheres to the core evaluation logic.

## When to Use
When condition a (meeting before 09:00) is true and the hotel-selection-condition-evaluation skill is applicable, with feedback validation for potential exceptions.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Feedback indicating potential exceptions or adjustments
- Other conditions (b, c, d, e, f) evaluated in order if condition a is false

## Workflow
1. Check if condition a is true (meeting time < 09:00)
2. [reuse skill: hotel-selection-condition-evaluation | when: condition a is true | provides: Hotel selection based on conditions a-f]
3. If the reuse reference returns a hotel but feedback rules it out, defer to subsequent conditions or default
4. Validate hotel selection against feedback and other conditions

## Verification
- Confirm meeting time is strictly before 09:00
- Check if the reuse reference returns a valid hotel
- Ensure no higher-priority conditions override this rule
- Validate hotel selection matches the first true condition or default

## Constraints / Guardrails
- Only applicable when condition a is true and feedback doesn't invalidate the result
- Preserves original condition evaluation order for conditions b-f
- Does not conflict with other condition-based hotel selections
- Requires manual validation if feedback contradicts the result

## Output
Hotel selection result from the shared evaluation process (e.g., "Songting Hotel", "Qinglan Hotel", or default)
