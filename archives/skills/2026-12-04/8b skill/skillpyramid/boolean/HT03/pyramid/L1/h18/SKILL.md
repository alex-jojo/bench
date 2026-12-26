---
name: ht03-h18
description: |
  Selects hotel based on condition evaluation workflow when a, b, c are false
---

# HT-ht03-h18 Hotel Selection

## Purpose
Selects the contract hotel when conditions a (meeting time), b (intercity transport), and c (trip duration) are all false, using the standardized condition evaluation workflow.

## When to Use
- When conditions a, b, and c are explicitly false
- When the default hotel selection process is required
- When the shared condition evaluation workflow should handle remaining conditions

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting schedule (a condition)
- Intercity transport details (b condition)
- Trip duration (c condition)
- Arrival time (d condition)
- First visit status (e condition)
- Party size (f condition)

## Workflow
1. Check if conditions a (meeting before 09:00), b (train arrival), and c (three consecutive nights) are all false
2. If true, invoke the condition evaluation workflow to handle remaining conditions d, e, f
3. The workflow will select the hotel based on the first true condition among d, e, f
4. If all conditions (a, b, c, d, e, f) are false, default to Qinglan Hotel

## Verification
- Confirm the condition evaluation workflow is invoked when a, b, c are false
- Validate that the workflow handles remaining conditions d, e, f
- Ensure Qinglan Hotel is selected when all conditions are false

## Constraints / Guardrails
- Only applicable when a, b, and c are explicitly false
- Cannot override the standardized condition evaluation workflow
- Must reference the condition-evaluation-workflow for full condition checking

## Output
Selected hotel from the condition evaluation workflow's output

[reuse skill: condition-evaluation-workflow | when: a, b, c are false | provides: full condition checking]
