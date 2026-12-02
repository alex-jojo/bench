---
name: hotel-selection-condition-a
description: |
  Selects hotel based on condition a being true and other conditions false by reusing the standardized condition evaluation process.
---

# Hotel Selection for Condition a

## Purpose
Selects the correct hotel based on the condition evaluation process when condition a is true and all other conditions are false.

## When to Use
When condition a (meeting starts strictly before 09:00 on the day after check-in) is true, and all other conditions (b, c, d, e, f) are false.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in (e.g., 08:45)
- Conditions b-f: All false
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-f are evaluated in order | provides: hotel selection based on first true condition]
2. Confirm the selected hotel corresponds to condition a's mapped option (Songting Hotel) rather than the default Qinglan Hotel.

## Verification
Validate that the selected hotel matches the outcome of condition a's mapped option, not the default.

## Constraints / Guardrails
- Only applicable when condition a is true and all other conditions are false.
- Relies on the condition-evaluation-process skill for condition prioritization and mapping logic.
- Does not redefine condition-to-hotel mappings; those are handled by the shared process.

## Output
Selected hotel name (Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel)
