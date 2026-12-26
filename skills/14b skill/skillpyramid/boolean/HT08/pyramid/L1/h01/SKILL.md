---
name: HT-ht08-h01
description: |
  Select Yunbo Hotel when lead guest arrives by train (b = true) and checks in late-night (d = true), with condition a evaluated first via shared logic
---

# Hotel Selection for Train Arrival and Late Check-In

## Purpose
Determine the correct hotel selection when the lead guest arrives by train and checks in late-night, with condition a evaluated as the first priority using shared logic.

## When to Use
When the lead guest arrives by train (b = true), checks in at 22:00 on the check-in date (d = true), and condition a has been evaluated as false via the shared evaluation skill.

## Inputs / Expected Context
- Lead guest's arrival method (train, bus, flight, car)
- Local arrival time on check-in date
- Meeting start time (local to destination)
- Scheduled check-in date
- Lead guest's first-time visit status (e)
- Number of travelers (f)

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: meeting time and check-in date | provides: condition a evaluation]
2. If condition a is true, apply hotel selection logic based on a's priority
3. If condition a is false, check if arrival is by train (b = true) and late-night check-in (d = true)
4. If both b and d are true, select Yunbo Hotel
5. If conditions b and d are false, apply fallback hotel selection logic

## Verification
Confirm that condition a was evaluated first using the shared skill, and that Yunbo Hotel is selected only when b and d are true.

## Constraints / Guardrails
- This skill only applies when b and d are true
- Condition a must be evaluated before any other condition checks
- The evaluation must use local time at the destination

## Output
Hotel selection decision (Yunbo Hotel when conditions are met, otherwise fallback)
