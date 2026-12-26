---
name: HT-ht12-h11
description: |
  Selects Qinglan Hotel when condition a is true via condition evaluation sequence
---

# Hotel Selection for Condition a

## Purpose
Selects Qinglan Hotel when condition a (meeting before 09:00 on check-in day after) is true

## When to Use
When evaluating hotel options with priority condition checking and condition a is satisfied

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Condition evaluation result from shared sequence

## Workflow
1. [reuse skill: condition-priority-enforcement | when: conditions a/b/c are checked | provides: condition priority result]
2. If condition a is true, select Qinglan Hotel as per observation H11
3. If condition a is false, defer to other condition-specific skills for hotel selection

## Verification
Confirm Qinglan Hotel is selected when condition a is true and no higher-priority conditions are met

## Constraints / Guardrails
- Only applies when condition a is true
- Relies on shared condition evaluation for priority determination
- Does not handle condition b/c selection logic

## Output
Qinglan Hotel selection when condition a is true
