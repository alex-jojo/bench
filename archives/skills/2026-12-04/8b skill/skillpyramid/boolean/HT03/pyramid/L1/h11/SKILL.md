---
name: HT-ht03-h11
description: |
  Selects Yunbo Hotel when condition d (arrival at or after 22:00 on check-in date) is true
---

# HT-ht03-h11 Hotel Selection Rule

## Purpose
Selects **Yunbo Hotel** when condition `d` (arrival at or after 22:00 on the check-in date) is true, following the standardized condition evaluation workflow.

## When to Use
- When evaluating hotel selection based on arrival time
- When condition `d` is the first true condition in the priority order
- When the arrival time meets or exceeds 22:00 on the scheduled check-in date

## Inputs / Expected Context
- Scheduled check-in date and time
- Arrival time relative to 22:00 on the check-in date
- Condition evaluation results from the shared workflow

## Workflow
[reuse skill: condition-evaluation-workflow | when: condition d is true | provides: hotel selection based on first true condition]
- Evaluates conditions `a` → `c` → `d` → `e` → `f` in priority order
- Selects **Yunbo Hotel** when condition `d` is the first true condition
- Defaults to **Qinglan Hotel** if all conditions are false

## Verification
- Confirm **Yunbo Hotel** is selected when `d = true` and no higher-priority conditions are true
- Ensure the shared workflow handles condition mapping and priority rules
- Validate arrival time cutoff (22:00) is correctly enforced

## Constraints / Guardrails
- Only applies when condition `d` is the first true condition
- Cannot override the shared workflow's priority rules
- Requires accurate arrival time data for condition evaluation
- Must reference the shared workflow for condition mapping and default logic
