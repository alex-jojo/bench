---
name: HT-ht12-h04
description: |
  Hotel selection based on condition evaluation hierarchy with Qinglan Hotel as default
---

# Hotel Selection with Qinglan Default

## Purpose
Select hotel using condition evaluation hierarchy with Qinglan Hotel as default option

## When to Use
When selecting hotel for business trip with prioritized condition-checking and Qinglan Hotel as fallback

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition b (train intercity leg)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple travelers)

## Workflow
1. [reuse skill: condition-priority-enforcement | when: condition checking | provides: ordered condition assessment]
2. If condition a is true, select "Songting Hotel"
3. If condition b is true, select "Yunbo Hotel"
4. If condition c is true, select "Hechuan Hotel"
5. If all conditions are false, select "Qinglan Hotel" as default

## Verification
Confirm hotel selection follows the a → b → c condition priority sequence with Qinglan as final fallback

## Constraints / Guardrails
- Strict priority order: a > b > c
- Default only applies when all conditions are false
- Requires complete condition evaluation before default selection

## Output
Selected hotel name based on condition evaluation hierarchy
