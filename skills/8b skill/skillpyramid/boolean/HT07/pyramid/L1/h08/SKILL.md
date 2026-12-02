---
name: ht07-h08-songting
description: |
  Selects Songting Hotel when condition `a` is the first true condition in the evaluation process.
---

# HT-ht07-h08: Songting Hotel Selection

## Purpose
Selects **Songting Hotel** when condition `a` (meeting before 09:00 on day after check-in) is the first true condition in the evaluation sequence.

## When to Use
When evaluating hotel selection for a trip where condition `a` is true and precedes all other conditions in the evaluation order.

## Inputs / Expected Context
- Condition `a`: Meeting starts strictly before 09:00 on the day after check-in
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
- Reuse of condition-evaluation-process to determine the first true condition

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions are evaluated | provides: first true condition]
2. If the first true condition is `a`, return **Songting Hotel** as the selected option.

## Verification
Confirm that Songting Hotel is selected when condition `a` is the first true condition, and the evaluation process correctly identifies it as the priority condition.

## Constraints / Guardrails
- Only applies when condition `a` is the first true condition in the evaluation order.
- Assumes the condition-evaluation-process correctly identifies `a` as the first true condition.
- Does not handle other condition mappings; relies on the shared process for evaluation.

## Output
Selected hotel name (Songting Hotel or another hotel based on the first true condition)
