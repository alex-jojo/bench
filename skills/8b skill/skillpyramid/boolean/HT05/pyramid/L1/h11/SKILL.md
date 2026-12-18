---
name: ht-ht05-h11
description: |
  Selects Hechuan Hotel when condition a (meeting before 09:00 on check-in day) is true.
---

# HT-HT05-H11: Hechuan Hotel (Condition a)

## Purpose
Selects **Hechuan Hotel** when condition **a** (meeting starts strictly before 09:00 on the day after check-in) is true.

## When to Use
When evaluating hotel selection and condition **a** is true.

## Inputs / Expected Context
- A condition evaluation workflow that includes checking **a**.
- A default hotel option for fallback.

## Workflow
[reuse skill: condition-evaluation-process | when: condition a is true | provides: hotel selection]
If condition **a** is true, return **Hechuan Hotel** as the selected option.

## Verification
Confirm that **Hechuan Hotel** is selected only when **a** is true and all prior conditions (b–f) are false.

## Constraints / Guardrails
- Only applies when **a** is true and evaluated before other conditions.
- Does not override selections from higher-priority conditions.

## Output
**Hechuan Hotel** if condition **a** is true; otherwise, delegates to the condition-evaluation-process for further checks.
