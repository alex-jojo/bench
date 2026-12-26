---
name: HT-ht07-h05
description: |
  Select Songting Hotel when condition a is true, otherwise delegate to shared default hotel selection.
---

# Songting Hotel Selection Based on Early Meeting Time

## Purpose
Determine if Songting Hotel should be selected based on the lead guest's early meeting time (condition a).

## When to Use
This skill is used when the first meeting starts strictly before 09:00 on the morning after check-in (condition a is true).

## Inputs / Expected Context
- Meeting start time strictly before 09:00 on the morning after check-in
- All six conditions (a-f) have not been previously evaluated

## Workflow
1. Verify condition a is true (meeting starts before 09:00 the morning after check-in)
2. If condition a is true, select Songting Hotel
3. If condition a is false, [reuse skill: default-qinglan-hotel-selection | when: conditions a-f explicitly false | provides: fallback hotel selection]

## Verification
- Confirm meeting time is before 09:00 on the morning after check-in
- Ensure no other conditions (b-c) have been evaluated before this rule
- Validate against historical cases where Songting Hotel was correctly selected for early meetings

## Constraints / Guardrails
- Only applicable when condition a is true
- Does not override other conditions that may be evaluated later in the sequence
- Requires proper evaluation order (a → b → c → default)

## Output
Songting Hotel is selected when condition a is true; otherwise, default hotel selection is delegated to the appropriate skill.
