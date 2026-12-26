---
name: HT-ht07-h17
description: |
  Selects Hechuan Hotel when condition a is met, leveraging standardized condition evaluation logic.
---

## Purpose
Selects Hechuan Hotel when condition a is met, leveraging standardized condition evaluation logic.

## When to Use
When evaluating hotel selection for trips where a meeting starts strictly before 09:00 on the day after check-in.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. Check if condition a is true (meeting before 09:00 next day)
2. [reuse skill: condition-evaluation-process | when: condition a is true | provides: hotel selection based on condition priority]
3. The selected hotel is determined by the process, which maps condition a to Hechuan Hotel.

## Verification
Confirm Hechuan Hotel is selected when condition a is true, with proper delegation to the standardized evaluation process.

## Constraints / Guardrails
- Only applies when condition a is true
- Relies on condition-evaluation-process for condition prioritization and fallback logic
- Does not handle condition mappings for other conditions (b, c, d, e, f)

## Output
Selected hotel name (Songting Hotel, Yunbo Hotel, Hechuan Hotel, or Qinglan Hotel)
