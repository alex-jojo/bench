---
name: Hechuan Hotel
description: |
  Hotel selection based on condition priority and train arrival criteria
---

# Hechuan Hotel Selection

## Purpose
Select Hechuan Hotel when the lead guest's final intercity leg is a train (condition b) and arrival is at or after 22:00 on the check-in date, using the condition priority evaluation system.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true)
- When the arrival time is at or after 22:00 on the check-in date (condition d is true)
- When the condition priority evaluation system is in use

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
1. [reuse skill: hotel-selection-condition-priority | when: condition evaluation | provides: hotel selection based on first true condition]
2. Output the selected hotel from the shared condition-priority skill

## Verification
- Confirm that condition b (train arrival) is true
- Verify that the arrival time meets condition d requirements if condition b is false
- Validate the condition priority evaluation system is correctly applied

## Constraints / Guardrails
- Prioritize condition b (train arrival) over other conditions
- Ensure condition a (meeting time) is evaluated before condition b
- Maintain compatibility with other conditions (c, d, e, f) when applicable

## Output
Hotel selection based on first true condition (a, b, c, d) or default (Qinglan Hotel)
