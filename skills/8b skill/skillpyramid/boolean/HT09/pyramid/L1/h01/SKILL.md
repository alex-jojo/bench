---
name: ht-ht09-h01
description: |
  Selects Qinglan Hotel when condition b (train intercity leg) is true, using standardized condition evaluation order
---

# Hotel Selection for Qinglan Hotel (Condition b)

## Purpose
Selects Qinglan Hotel when the lead guest's intercity leg is a train (condition b), using the standardized condition evaluation order.

## When to Use
- Condition b (train intercity leg) is true
- Hotel selection requires condition-based prioritization
- Standardized evaluation order (a → b → c) is in effect

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option
- Reuse of condition-evaluation-order logic

## Workflow
[reuse skill: condition-evaluation-order | when: condition b is true | provides: ordered condition checking]
1. Evaluate conditions a → b → c using the shared condition-evaluation-order logic
2. If condition b is true, select Qinglan Hotel
3. If condition b is false, proceed to evaluate condition c
4. If all conditions are false, apply default hotel option

## Verification
- Confirm condition b (train intercity leg) is prioritized after condition a
- Validate Qinglan Hotel selection when condition b is true
- Ensure no condition overrides another in the sequence

## Constraints / Guardrails
- Must be used with the condition-evaluation-order skill
- Evaluation order cannot be modified without revalidation
- Default logic must be explicitly defined for each use case

## Output
- Qinglan Hotel when condition b is true
- Standardized condition evaluation result when conditions fail
