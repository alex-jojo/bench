---
name: HT-ht02-h06
description: |
  Determine the contract hotel based on priority conditions, with reuse of the Songting Hotel selection logic for meeting before 09:00.
---

# Hotel Selection for Priority Conditions

## Purpose
Select the contract hotel based on the first true condition in the evaluation sequence, with reuse of the Songting Hotel logic for condition a.

## When to Use
- When evaluating conditions a, b, c, d, e, f in order, and the first true condition determines the hotel.
- Specifically, reuse the Songting Hotel selection logic when condition a is true and evaluated first.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Condition b: Lead guest arrives by train (true for trains, false for buses, flights, cars).
- Condition c: Booking covers at least three consecutive nights.
- Condition d: Arrival at or after 22:00 on check-in date.
- Condition e: First visit to destination.
- Condition f: At least two travelers.

## Workflow
1. Check if condition a is true (meeting before 09:00).  
   [reuse skill: select-songting-for-meeting-before-0900 | when: a is true | provides: Songting Hotel selection]
2. If a is false, evaluate condition b (train) and d (arrival time) in order.  
   - If d is true (arrival at 22:30 or later), select Hechuan Hotel.  
   - If b is true (train) but d is also true, prioritize d over b.  
3. If no conditions are true, use the default hotel selection logic.

## Verification
- Confirm condition a is true and evaluated first, ensuring the reuse reference applies correctly.  
- Validate that d overrides b when both are true, leading to Hechuan Hotel.  
- Ensure the workflow adheres to the priority order of conditions (a → b → c → d → e → f).

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation sequence.  
- Does not interfere with existing logic for conditions b, c, d, e, f.  
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).

## Output
- Songting Hotel (when a is true and first evaluated).  
- Hechuan Hotel (when d is true and overrides b).  
- Default hotel selection logic if no conditions are met.
