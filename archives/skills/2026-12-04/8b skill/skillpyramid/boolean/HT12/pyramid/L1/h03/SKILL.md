---
name: HT-ht12-h03
description: |
  Selects "Songting Hotel" when condition-priority-enforcement identifies condition b as the first true condition in the a → b → c priority sequence
---

# Hotel Selection for Train Intercity Leg

## Purpose
Selects "Songting Hotel" when the lead guest's intercity leg is a train (condition b) and condition-priority-enforcement identifies b as the first true condition in the evaluation sequence

## When to Use
When the lead guest's intercity leg is a train (condition b) and the condition-priority-enforcement skill identifies b as the first true condition in the a → b → c priority sequence

## Inputs / Expected Context
- Condition evaluation result from [reuse skill: condition-priority-enforcement | when: conditions checked | provides: first true condition]
- Hotel selection criteria based on condition evaluation order

## Workflow
1. [reuse skill: condition-priority-enforcement | when: conditions checked | provides: first true condition]
2. If the first true condition is b (train intercity leg), select "Songting Hotel"

## Verification
Confirm "Songting Hotel" is selected only when condition-priority-enforcement identifies condition b as the first true condition in the a → b → c priority sequence

## Constraints / Guardrails
- Only applies when condition-priority-enforcement identifies condition b as the first true condition
- Requires prior execution of condition-priority-enforcement to determine condition priority
- Does not handle other hotel selections (e.g., for conditions a, c, or default)

## Output
"Songting Hotel" when condition-priority-enforcement identifies condition b as the first true condition in the a → b → c priority sequence
