---
name: HT-ht08-h20
description: |
  Skill for Instance H20 with condition-a reuse
---

# Hotel Selection for Instance H20

## Purpose
Select the appropriate hotel based on condition evaluation order, with explicit reuse of condition-a validation

## When to Use
When processing hotel selection for instance H20 with specific condition constraints

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- Arrival time at hotel (local to destination)
- Travel method for final intercity leg
- Number of nights booked
- Lead guest's visit history to destination

## Workflow
1. Evaluate condition a using [reuse skill: evaluate-condition-a-check | when: meeting time validation | provides: condition a boolean result]
2. Check if condition d is true (arrival at or after 22:00 on check-in date)
3. If d is true, select Qinglan Hotel
4. If d is false, evaluate other conditions in order
5. If all conditions are false, apply default hotel selection logic

## Verification
Confirm that condition-a evaluation uses the shared skill and that Qinglan Hotel is selected when d is true

## Constraints / Guardrails
- Must use shared condition-a evaluation for consistency
- Default hotel selection logic remains unspecified
- Condition evaluation order must be strictly followed

## Output
Hotel selection decision based on condition evaluation, with Qinglan Hotel selected when d is true
