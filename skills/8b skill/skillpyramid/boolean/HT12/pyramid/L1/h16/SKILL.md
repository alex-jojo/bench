---
name: ht12-h16-songting
description: |
  Selects "Songting Hotel" when condition a is the first true condition in the priority sequence
---

# HT-12-H16 Songting Hotel Selection

## Purpose
Selects "Songting Hotel" when condition a (meeting before 09:00 on check-in day after) is the first true condition in the priority sequence

## When to Use
When evaluating hotel selection for trips where condition a is the first true condition in the a → b → c priority sequence

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting times
- Condition a status (meeting before 09:00 on check-in day after)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Condition d status (arrival after 22:00)
- Condition e status (first visit)
- Condition f status (multiple travelers)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: condition checks | provides: priority evaluation]
2. If condition a is the first true condition:
   - Select "Songting Hotel" as required choice
3. If condition a is false:
   - Allow other skills to handle condition b or c evaluations

## Verification
Confirm "Songting Hotel" is selected only when condition a is the first true condition in the evaluation sequence

## Constraints / Guardrails
- Only applies when condition a is the first true condition
- Does not handle condition b or c mappings
- Requires proper condition status inputs for accurate evaluation

## Output
"Songting Hotel" selection when condition a is the first true condition in the a → b → c priority sequence
