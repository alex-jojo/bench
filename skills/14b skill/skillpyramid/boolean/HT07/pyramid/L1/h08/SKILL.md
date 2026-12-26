---
name: HT-ht07-h08
description: |
  **Skill for Instance H08** with default hotel fallback
---

# Hotel Selection for Instance H08

## Purpose
Select Songting Hotel when condition a is true, or fall back to Qinglan Hotel as the default if all conditions (a-f) are false.

## When to Use
This skill is used when evaluating the hotel selection for instance H08, prioritizing condition a and delegating to the default rule if a is false.

## Inputs / Expected Context
- Condition a status (meeting before 09:00 on the morning after check-in)
- All six conditions (a-f) status for fallback logic

## Workflow
1. Verify that condition a is true (meeting starts strictly before 09:00 on the morning after check-in).
2. If a is true, select **Songting Hotel**.
3. If a is false, [reuse skill: default-qinglan-hotel-selection | when: all conditions a-f are false | provides: default hotel selection].

## Verification
- Confirm that condition a is explicitly evaluated first.
- Ensure that Songting Hotel is selected when a is true.
- Validate that the default Qinglan Hotel is used when a is false and all conditions (a-f) are false.

## Constraints / Guardrails
- This skill only handles condition a explicitly; other conditions are evaluated by the default rule.
- The fallback to Qinglan Hotel only applies when all conditions (a-f) are false.

## Output
- **Songting Hotel** if condition a is true.
- **Qinglan Hotel** if condition a is false and all conditions (a-f) are false.
