---
name: HT-ht07-h18
description: |
  Determines hotel selection when condition a is true, leveraging shared condition evaluation logic.
---

# HT-ht07-h18 - Hotel Selection for Condition a

## Purpose
Selects a hotel based on condition a (meeting before 09:00 after check-in) using standardized condition evaluation logic.

## When to Use
When condition a is true and other conditions are false, or when determining hotel selection for this specific scenario.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the day after check-in
- Condition d: Arrival after 22:00 on check-in date (ignored if a is true)
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation-process | when: conditions a-d are evaluated | provides: priority-based condition check]
2. If condition a is true, select **Songting Hotel** (as per resolved mapping).
3. If condition a is false, fall back to condition-evaluation-process for other conditions.

## Verification
Confirm hotel selection matches condition a's mapped option (Songting Hotel) when a is true.

## Constraints / Guardrails
- Only applies when condition a is true and other conditions are false.
- Relies on condition-evaluation-process for condition prioritization.

## Output
Selected hotel name (Songting Hotel or default Qinglan Hotel)
