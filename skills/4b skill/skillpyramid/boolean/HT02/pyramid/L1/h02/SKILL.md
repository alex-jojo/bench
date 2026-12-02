---
name: HT-ht02-h02
description: |
  Determine the contract hotel based on the first true condition in the evaluation sequence
---

# HT-ht02-h02: Hotel Selection Based on First True Condition

## Purpose
Select the appropriate hotel based on the first true condition in the evaluation sequence, delegating to specialized skills for specific conditions.

## When to Use
- When evaluating hotel selection based on the first true condition (a, b, c, d, e, f) in the ordered condition check.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Condition b: Train arrival (true for trains).
- Condition c: At least three consecutive nights.
- Condition d: Arrival at or after 22:00 on check-in date.
- Condition e: Lead guest's first visit to destination.
- Condition f: At least two travelers on trip.

## Workflow
1. Check if condition a is true (meeting starts before 09:00).  
   [reuse skill: select-songting-for-meeting-before-0900 | when: a is true | provides: Songting Hotel]  
2. If a is false, check condition b (train arrival). If true, select Yunbo Hotel.  
3. If b is false, check condition c (3 nights). If true, select Hechuan Hotel.  
4. If all conditions fail, default to Qinglan Hotel.

## Verification
- Confirm the meeting time is strictly before 09:00 on the day after check-in.  
- Ensure no higher-priority condition (b, c, d, e, f) is true and overrides a.  
- Validate the hotel selection matches the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation sequence.  
- Does not override other conditions if they are true and evaluated first.  
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).  
- Conditions are evaluated in order: a → b → c → d → e → f.

## Output
The contract hotel selected based on the first true condition in the evaluation sequence.
