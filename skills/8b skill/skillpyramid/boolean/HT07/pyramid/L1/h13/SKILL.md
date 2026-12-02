---
name: ht-ht07-h13
description: |
  Maps condition a to Songting Hotel when evaluating hotel selection
---

# HT-ht07-h13: Condition a Mapping

## Purpose
Specifies that condition **a** (meeting before 09:00 on check-in day) maps to **Songting Hotel** in the condition evaluation process.

## When to Use
When condition **a** is true during hotel selection, and other conditions (b, c, d, e, f) are false.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
[reuse skill: condition-evaluation-process | when: condition a is true | provides: Songting Hotel]
If condition **a** is true, the hotel selection process will map this to **Songting Hotel**. This rule applies only when no higher-priority conditions (b, c, d, e, f) are true.

## Verification
Confirm that when condition **a** is true and all higher-priority conditions are false, **Songting Hotel** is selected.

## Constraints / Guardrails
- Only applicable when condition **a** is true and no higher-priority conditions are met.
- Does not override mappings from other conditions (b, c, d, e, f).

## Output
Songting Hotel (when condition **a** is true and no higher-priority conditions are true)
