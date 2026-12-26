---
name: HT-ht03-h08
description: |
  Select **Songting Hotel** when conditions **e (first visit)** and **b (train arrival)** are both true, using shared condition evaluation logic.
---

# Provisional Skill for Instance H08

## Purpose
Select **Songting Hotel** when conditions **e (first visit)** and **b (train arrival)** are both true, using shared condition evaluation logic.

## When to Use
When the lead guest's first visit (e) and train arrival (b) are both true, and the task requires evaluating conditions in order with a fallback default.

## Inputs / Expected Context
- A business trip itinerary with explicit values for conditions a-f.
- The shared skill `condition-evaluation-for-hotel-selection` must be available for reuse.

## Workflow
1. [reuse skill: condition-evaluation-for-hotel-selection | when: conditions a-f | provides: hotel selection]
2. The shared evaluation logic will prioritize **Songting Hotel** if conditions **e (first visit)** and **b (train arrival)** are both true, based on predefined mappings.

## Verification
- Confirm that the shared condition evaluation was triggered and executed in order.
- Verify that **Songting Hotel** was selected when both **e** and **b** were true, or the default otherwise.

## Constraints / Guardrails
- This skill relies entirely on the shared evaluation logic for condition ordering and hotel mapping.
- No local condition checks are implemented here; all logic is delegated.

## Output
The hotel selected by the shared evaluation logic, with **Songting Hotel** prioritized when conditions **e** and **b** are true.
