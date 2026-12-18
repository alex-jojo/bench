---
name: ht-ht05-h02
description: |
  Selects Qinglan Hotel when condition **a** (meeting before 09:00 on check-in day) is true, leveraging the standardized condition evaluation workflow.
---

# HT-HT05-H02: Qinglan Hotel (Condition a)

## Purpose
Selects **Qinglan Hotel** when condition **a** is true, using the standardized condition evaluation workflow.

## When to Use
When evaluating hotel selection and condition **a** (meeting before 09:00 on check-in day) is true.

## Inputs / Expected Context
- A condition evaluation context with **a** as a valid condition.
- A default hotel option for fallback.

## Workflow
[reuse skill: condition-evaluation-process | when: condition a is true | provides: hotel selection]
1. Evaluate condition **a** (meeting before 09:00 on check-in day). If true, return **Qinglan Hotel** as the selected hotel.
2. If **a** is false, proceed with the shared condition evaluation process for other conditions.

## Verification
Confirm **Qinglan Hotel** is selected when **a** is true. Validate fallback to default if **a** is false and other conditions are also false.

## Constraints / Guardrails
- Only applies when **a** is true and conditions are evaluated in sequence.
- Does not override results from higher-priority conditions in the shared process.

## Output
**Qinglan Hotel** if condition **a** is true; otherwise, result from the shared condition evaluation process.
