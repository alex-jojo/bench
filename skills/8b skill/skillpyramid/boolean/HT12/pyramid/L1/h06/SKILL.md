---
name: HT-ht12-h06
description: |
  Hotel selection based on condition evaluation with priority enforcement and specific hotel mappings
---

# Hotel Selection with Priority Enforcement

## Purpose
Select a hotel based on prioritized condition evaluation (a → b → c) with specific hotel mappings for each condition

## When to Use
When selecting a hotel based on trip itinerary conditions with prioritized condition-checking and specific hotel assignments

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition b (train intercity leg)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple travelers)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: condition-checking | provides: priority evaluation]
2. If condition a is true, select **Songting Hotel**
3. If condition b is true, select **Yunbo Hotel**
4. If condition c is true, select **Hechuan Hotel**
5. If all conditions are false, default to **Qinglan Hotel**

## Verification
Confirm hotel selection matches the first true condition in the a → b → c priority sequence with corresponding hotel mapping

## Constraints / Guardrails
- Strict priority order: a > b > c
- Only first true condition determines outcome
- Hotel mappings are specific to this skill

## Output
Selected hotel based on condition evaluation priority with specific hotel assignments
