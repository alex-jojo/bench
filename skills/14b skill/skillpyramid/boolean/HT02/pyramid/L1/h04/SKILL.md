---
name: ht-ht02-h04
description: |
  Applies exclusion logic for Qinglan Hotel when condition a is true and e is false, then delegates to core condition evaluation logic
---

# Hotel Selection Rule for HT-ht02-h04

## Purpose
Identify when Qinglan Hotel is excluded by condition a (early meeting) combined with e (not first visit), then delegate to core condition evaluation logic

## When to Use
When analyzing a trip itinerary where the lead guest's first meeting occurs before 09:00 on the day after check-in and they have visited the city before

## Inputs / Expected Context
- Boolean status of conditions a (meeting time) and e (first visit)
- Access to the core condition evaluation logic

## Workflow
1. Check if condition a is true (meeting starts before 09:00 on day after check-in)
2. Check if condition e is false (lead guest has visited city before)
3. If both are true, trigger exclusion logic for Qinglan Hotel
4. [reuse skill: core-condition-evaluation-logic | when: condition evaluation needed | provides: hotel selection based on first true condition]
5. Use the output from the core condition evaluation logic to determine the correct hotel

## Verification
Confirm Qinglan Hotel is excluded when a=true and e=false, then validate that the core condition evaluation logic correctly selects an alternative hotel

## Constraints / Guardrails
- Only applies when both a=true and e=false
- Does not override the core condition evaluation logic's final decision
- Requires explicit access to condition evaluation results

## Output
Hotel selection result from the core condition evaluation logic (excluding Qinglan when a=true and e=false)
