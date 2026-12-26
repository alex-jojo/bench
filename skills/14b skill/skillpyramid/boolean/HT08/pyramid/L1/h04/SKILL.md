---
name: HT-ht08-h04
description: |
  **Provisional Skill for Instance H04 with Condition A Delegation**
---

# Evaluate Condition A Check and Hotel Exclusion Logic

## Purpose
Determine if condition a applies using a shared evaluation skill, then apply instance-specific logic to rule out "Songting Hotel" under specific condition combinations.

## When to Use
When assessing hotel selection logic for instance H04, this check must be performed first to determine if condition a applies, followed by instance-specific rule application.

## Inputs / Expected Context
- Meeting start time (local to destination)
- Scheduled check-in date
- Intercity travel mode (train, bus, flight, car)
- Number of consecutive nights booked

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: assessing condition a | provides: boolean result for condition a]
2. If condition a is true, and intercity travel is a train (b = true) and stay includes three consecutive nights (c = true), rule out "Songting Hotel" as the correct selection
3. If condition a is false, proceed to evaluate other conditions (b, c, or default) for hotel selection

## Verification
Check that the reused evaluate-condition-a-check skill validates the meeting time against the 09:00 cutoff using local time at the destination, and confirm that "Songting Hotel" is excluded when conditions a, b, and c are all true.

## Constraints / Guardrails
- This skill only evaluates condition a via reuse, it does not select hotels
- The check is strictly time-based and does not consider other conditions
- The evaluation must use local time at the destination
- Only applies to instance H04 with specific condition combinations

## Output
Boolean result indicating whether condition a is true (true) or false (false), with instance-specific rule application to exclude "Songting Hotel" under conditions a, b, and c
