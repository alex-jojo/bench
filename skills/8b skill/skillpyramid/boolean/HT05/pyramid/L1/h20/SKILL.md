---
name: HT-ht05-h20
description: |
  Selects Qinglan Hotel when condition a is true by reusing the condition-evaluation-process.
---

# HT-ht05-h20

## Purpose
Select the Qinglan Hotel when condition a (a meeting starts strictly before 09:00 on the day after check-in) is true.

## When to Use
When evaluating hotel options and condition a is true.

## Inputs / Expected Context
- The condition-evaluation-process skill to determine the first true condition.
- The specific mapping for condition a to Qinglan Hotel.

## Workflow
1. [reuse skill: condition-evaluation-process | when: condition a is true | provides: hotel selection]
2. If condition a is true, apply the mapping to Qinglan Hotel.

## Verification
Confirm that condition a is evaluated first, and Qinglan Hotel is selected when true.

## Constraints / Guardrails
- Only applicable when condition a is true.
- Relies on the condition-evaluation-process for sequential condition checks.

## Output
Qinglan Hotel when condition a is true.
