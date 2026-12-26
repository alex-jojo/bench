---
name: ht-evaluate-conditions-in-order
description: |
  Evaluate conditions a through f in strict sequence to determine the first applicable hotel mapping.
---

# Evaluate Conditions in Strict Order for Hotel Selection

## Purpose
Provide a reusable mechanism to evaluate business trip conditions in a fixed order (a → b → c → d → e → f) and select the first applicable hotel mapping according to the task rules.

## When to Use
When determining which hotel to book based on a company's travel itinerary, following the shared evaluation logic across all instances.

## Inputs / Expected Context
- A business trip itinerary with observations about:
  - Meeting times after check-in (condition a)
  - Lead guest's final intercity transportation (condition b)
  - Booking duration (condition c)
  - Hotel arrival time (condition d)
  - First visit status (condition e)
  - Number of travelers (condition f)

## Workflow
1. Evaluate condition a: Is the first meeting after check-in strictly before 09:00?
2. If a is false, evaluate condition b: Is the lead guest's final intercity leg a train?
3. If b is false, evaluate condition c: Does the booking cover at least three consecutive nights?
4. If c is false, evaluate condition d: Is the hotel arrival at or after 22:00 on check-in date?
5. If d is false, evaluate condition e: Is this the lead guest's first visit to the destination?
6. If e is false, evaluate condition f: Are at least two people on the trip?
7. Select the hotel associated with the first true condition in this sequence.
8. If all conditions are false, use the default hotel (Qinglan Hotel).

## Verification
- Confirm that conditions are evaluated in the exact order a → b → c → d → e → f.
- Ensure that the first true condition determines the hotel selection.
- Validate that the default hotel is used only when all conditions are false.

## Constraints / Guardrails
- The evaluation order is strictly enforced (a must be checked before b, etc.).
- The default hotel (Qinglan Hotel) is used only when no conditions are met.
- No condition can be evaluated out of sequence or skipped.

## Output
The selected hotel name (Songting, Yunbo, Hechuan, or Qinglan) based on the first true condition in the evaluation sequence.
