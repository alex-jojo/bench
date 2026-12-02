---
name: ht-ht09-h04
description: |
  Hotel selection for first-time visitors arriving after 22:00 with single occupancy
---

# Hotel Selection for First-Time Visitors

## Purpose
Selects appropriate hotel for first-time visitors arriving after 22:00 with single occupancy using standardized condition evaluation.

## When to Use
- First-time visitor to destination city
- Arrival after 22:00 on check-in date
- Single occupant with no group travel

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Condition d status (arrival ≥22:00)
- Condition e status (first visit)
- Default hotel option

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions a-c | provides: ordered condition check]
2. If default is triggered:
   a. Check condition d (arrival ≥22:00)
   b. Check condition e (first visit)
   c. Select hotel with late-check-in flexibility and first-time visitor amenities
   d. Exclude Qinglan Hotel based on historical feedback

## Verification
- Confirm condition evaluation order delegation
- Validate default logic application when all conditions fail
- Ensure late arrival (d) and first visit (e) factors are considered

## Constraints / Guardrails
- Requires condition-evaluation-order skill for condition checking
- Must use explicit default logic for single-occupancy first-time visitors
- Qinglan Hotel is invalid for this scenario

## Output
- Selected hotel from Songting, Yunbo, or Hechuan based on arrival timing and first-time visitor needs
