---
name: HT-ht07-h05
description: |
  Selects Songting Hotel when condition a (meeting before 09:00 next day) is true
---

# HT-ht07-h05 - Songting Hotel Selection

## Purpose
Selects Songting Hotel when condition **a** is true (meeting starts strictly before 09:00 on the day after check-in).

## When to Use
When condition **a** is true, triggering the Songting Hotel selection.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
[reuse skill: condition-evaluation-process | when: condition a is true | provides: Songting Hotel selection]
1. Verify condition **a** is true (meeting before 09:00 next day)
2. The standardized condition evaluation process will select **Songting Hotel** as the mapped option for condition **a**

## Verification
Confirm the selected hotel is **Songting Hotel** when condition **a** is true and all higher-priority conditions (b-f) are false.

## Constraints / Guardrails
- Only applies when condition **a** is true
- Does not override lower-priority conditions (b-f)
- Requires proper condition evaluation order

## Output
Songting Hotel
