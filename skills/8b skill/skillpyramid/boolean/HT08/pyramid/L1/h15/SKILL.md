---
name: hotel-selection-a
description: |
  Selects **Songting Hotel** when condition **a** (a meeting starts strictly before 09:00 on the morning after check-in) is met, using the standardized condition evaluation workflow.
---

# Hotel Selection for Condition A

## Purpose
Selects **Songting Hotel** when condition **a** (a meeting starts strictly before 09:00 on the morning after check-in) is met, using the standardized condition evaluation workflow.

## When to Use
- When condition **a** is explicitly true
- When the shared condition evaluation process identifies **a** as the first true condition

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (condition a)
- Output from the condition-evaluation-workflow indicating **a** as the first true condition

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a/b/c are evaluated | provides: first true condition]
2. If the evaluation result is condition **a**, select **Songting Hotel**
3. If the evaluation result is not **a**, defer to other condition-specific selection skills

## Verification
- Confirm the evaluation process identifies **a** as the first true condition
- Validate **Songting Hotel** is selected when **a** is true
- Ensure no direct condition checks are performed locally

## Constraints / Guardrails
- Only applies when **a** is the first true condition
- Relies on the shared condition evaluation workflow for accurate condition detection
- Does not handle other conditions (b, c, d, e, f)
