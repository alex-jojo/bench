---
name: hotel-selection-by-condition-b
description: |
  Selects hotel based on condition evaluation results, delegating condition checking to a shared process
---

# Hotel Selection for Condition b

## Purpose
Determines the appropriate hotel based on evaluated conditions, using a shared condition-checking workflow.

## When to Use
- When selecting a hotel for a trip with a train intercity leg (condition b)
- When the condition evaluation process is already completed

## Inputs / Expected Context
- Result from condition-evaluation-workflow indicating the applicable condition
- Hotel mappings for conditions and default fallback

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: conditions a→b→c are evaluated | provides: condition priority result]
2. Based on the first true condition from the evaluation:
   - If condition **b** (train arrival) is true, select **Yunbo Hotel**
   - If condition **d** (arrival after 22:00) is true and **b** is false, use default fallback
   - Avoid **Hechuan Hotel** in all cases due to prior incorrect association

## Verification
- Confirm condition-evaluation-workflow is triggered
- Validate hotel selection aligns with the first true condition
- Ensure **Hechuan Hotel** is not selected

## Constraints / Guardrails
- Depends on correct execution of condition-evaluation-workflow
- Assumes condition mappings are properly defined in the evaluation process
- Does not handle condition evaluation logic itself

## Output
- "Yunbo Hotel" for condition b
- Default fallback if no conditions apply
