---
name: condition-a-hechuan-hotel
description: |
  Maps condition a (meeting starts strictly before 09:00 on the day after check-in) to Hechuan Hotel
---

# Condition A Hotel Mapping

## Purpose
Selects Hechuan Hotel when condition `a` (meeting starts strictly before 09:00 on the day after check-in) is true

## When to Use
- When evaluating hotel selection based on condition `a`
- When condition `a` is confirmed true through the shared evaluation workflow

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting schedule (specifically, a meeting that starts strictly before 09:00 on the day after check-in)
- Confirmation that condition `a` is true through the shared evaluation workflow

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: condition a is true | provides: hotel selection]
2. If condition `a` is confirmed true, select **Hechuan Hotel** as the required contract hotel

## Verification
- Confirm Hechuan Hotel is selected when condition `a` is true
- Ensure no other hotel is selected when condition `a` is true
- Validate that condition `a` is evaluated before other conditions in the shared workflow

## Constraints / Guardrails
- Only applies when condition `a` is explicitly true
- Cannot override the shared workflow's condition priority order
- Requires confirmation from the shared evaluation workflow before selecting this hotel
