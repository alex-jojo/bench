---
name: ht03-h09
description: |
  Maps condition a (meeting before 09:00) to Songting Hotel through the shared condition evaluation workflow
---

# HT-ht03-h09: Condition a Hotel Mapping

## Purpose
Selects Songting Hotel when condition `a` (meeting starts strictly before 09:00 on the day after check-in) is true, using the standardized condition evaluation workflow.

## When to Use
- When evaluating hotel selection for trips where `a = true`
- As part of the priority-based condition evaluation process

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting schedule (specifically, a meeting starting before 09:00 on the day after check-in)
- Hotel selection rules from the shared condition evaluation workflow

## Workflow
[reuse skill: condition-evaluation-workflow | when: a = true | provides: Songting Hotel selection]
1. Delegates to the shared condition evaluation workflow
2. When condition `a` is true, returns **Songting Hotel** as the selected hotel
3. If `a` is false, allows the workflow to evaluate subsequent conditions

## Verification
- Confirm Songting Hotel is selected when `a = true`
- Ensure workflow correctly delegates to the shared evaluation process
- Validate that other conditions are not prematurely evaluated

## Constraints / Guardrails
- Only applies when `a = true`
- Cannot override the shared workflow's priority order
- Must be used in conjunction with other condition-specific mapping skills
- Default behavior (Qinglan Hotel) only applies if all conditions are false
