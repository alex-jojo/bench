---
name: ht-ht09-h12
description: |
  Selects Yunbo Hotel when train arrival (b) and three consecutive nights (c) conditions are met after standardized condition evaluation
---

# Hotel Selection Based on Train Arrival and Night Count

## Purpose
Selects Yunbo Hotel when the lead guest arrives by train (condition b) and the trip includes at least three consecutive nights (condition c), following standardized condition evaluation order.

## When to Use
- Hotel selection requires evaluating train arrival and night count conditions
- Condition evaluation follows the standardized a → b → c order
- Default logic is applied when all conditions fail

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions a → b → c | provides: ordered condition check]
2. If the evaluation result matches condition b AND condition c being true, select Yunbo Hotel
3. If no conditions are met, apply default hotel selection

## Verification
- Confirm condition evaluation order (a → b → c) is enforced
- Validate Yunbo Hotel selection when both b and c are true
- Ensure default logic is used when all conditions fail

## Constraints / Guardrails
- Must be used with proper condition-to-hotel mappings
- Evaluation order cannot be modified without revalidation
- Default logic must be explicitly defined for each use case

## Output
- Selected hotel based on condition evaluation or default logic
