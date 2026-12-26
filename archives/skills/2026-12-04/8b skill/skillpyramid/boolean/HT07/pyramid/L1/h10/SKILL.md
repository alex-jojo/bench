---
name: ht-ht07-h10
description: |
  Excludes Yunbo Hotel when condition c (three consecutive nights) is true, using the standardized condition evaluation process.
---

# HT-ht07-h10 - Condition C Hotel Exclusion

## Purpose
Excludes Yunbo Hotel from consideration when condition c (three consecutive nights) is true, using the standardized condition evaluation process to ensure correct hotel selection.

## When to Use
When evaluating hotel options and condition c (three consecutive nights) is true, to ensure Yunbo Hotel is not selected.

## Inputs / Expected Context
- Condition c: Booking covers at least three consecutive nights
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
- Reuse of condition-evaluation-process for condition prioritization

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-f are evaluated | provides: prioritized hotel selection]
2. If condition c is true, explicitly exclude Yunbo Hotel from the final selection.
3. Return the hotel selected by the condition-evaluation-process, ensuring Yunbo is not chosen when condition c applies.

## Verification
Confirm the selected hotel is not Yunbo Hotel when condition c is true, while maintaining the prioritization logic from condition-evaluation-process.

## Constraints / Guardrails
- Only applies when condition c is true
- Does not override other condition mappings from condition-evaluation-process
- Requires proper condition evaluation order from the referenced skill

## Output
Selected hotel name (Songting Hotel, Hechuan Hotel, or Qinglan Hotel when condition c is true)
