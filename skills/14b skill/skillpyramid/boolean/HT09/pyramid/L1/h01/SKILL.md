---
name: HT-ht09-h01
description: |
  **Skill:** Select Qinglan Hotel when both b = true and e = true
---

# HT-ht09-h01 Hotel Selection Rule

## Purpose
Select Qinglan Hotel for business trips where the lead guest's final intercity leg is a train (b = true) and it is their first visit to the destination (e = true).

## When to Use
When evaluating hotel selection for a business trip and both conditions b and e are true.

## Inputs / Expected Context
- Business trip itinerary with conditions a-f evaluated
- [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection based on first true condition]

## Workflow
1. Delegate condition evaluation to [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection based on first true condition]
2. When the evaluation identifies that both b = true (final intercity leg is a train) and e = true (first visit to destination), select Qinglan Hotel

## Verification
- Confirm that conditions b and e were evaluated as true
- Verify that the evaluation order was followed correctly
- Ensure Qinglan Hotel was selected as the result

## Constraints / Guardrails
- This rule only applies when both b and e are true
- Evaluation must follow the a→b→c→d→e→f order
- Hotel selection stops at the first true condition

## Output
Qinglan Hotel when conditions b and e are both true
