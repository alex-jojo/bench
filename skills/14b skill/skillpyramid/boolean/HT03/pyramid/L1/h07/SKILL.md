---
name: HT-ht03-h07
description: |
  Selects Qinglan Hotel when Condition a (early meeting) is true using shared condition evaluation logic.
---

# Hotel Selection for Instance H07

## Purpose
Select Qinglan Hotel when Condition a (early meeting) is the first true condition in the ordered sequence.

## When to Use
When Condition a is true and no prior conditions (a-f) have been evaluated as true in the ordered sequence.

## Inputs / Expected Context
- Business trip itinerary with explicit values for conditions a-f
- Access to the shared condition-evaluation-for-hotel-selection skill

## Workflow
1. [reuse skill: condition-evaluation-for-hotel-selection | when: evaluating conditions a-f | provides: ordered condition evaluation]
2. If Condition a is the first true condition in the sequence, select Qinglan Hotel.
3. If no conditions are true, apply the default hotel selection via the shared evaluation logic.

## Verification
- Confirm Condition a was evaluated before other conditions
- Verify Qinglan Hotel was selected when Condition a was true
- Ensure fallback to default hotel occurs if all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Qinglan Hotel selection only applies when Condition a is the first true condition
- Default hotel selection applies when Condition a is false

## Output
Qinglan Hotel (when Condition a is true) or default hotel (when all conditions are false)
