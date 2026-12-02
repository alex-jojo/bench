---
name: HT-ht12-h12
description: |
  Selects hotel based on condition evaluation results using shared priority enforcement
---

# Hotel Selection with Condition Priority

## Purpose
Determines hotel selection by applying condition evaluation results from a shared priority system

## When to Use
When selecting a hotel based on trip itinerary conditions with prioritized condition-checking

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition b (train intercity leg)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple travelers)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: conditions need priority checking | provides: condition priority result]
2. If the priority result is condition a: Select Songting Hotel
3. If the priority result is condition b: Select Yunbo Hotel
4. If the priority result is condition c: Select Hechuan Hotel
5. If no conditions met: Use default hotel selection

## Verification
Confirm hotel selection matches the first true condition in the a → b → c priority sequence

## Constraints / Guardrails
- Strict priority order: a > b > c
- Only first true condition determines outcome
- Must use shared condition evaluation logic
- Hotel selection mappings are specific to this skill

## Output
Hotel selection result based on condition priority evaluation
