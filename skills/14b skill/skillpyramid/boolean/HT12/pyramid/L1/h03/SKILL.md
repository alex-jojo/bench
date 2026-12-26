---
name: HT-ht12-h03
description: |
  **Skill:**
---

Use the shared evaluation logic to determine if **Songting Hotel** is the correct choice based on conditions **b** (train travel) and **f** (minimum two travelers).

# HT-ht12-h03: Select Songting Hotel via Shared Evaluation

## Purpose
Delegate hotel selection to the shared condition-evaluation process, with **Songting Hotel** as the target for cases where conditions **b** (train travel) and **f** (minimum two travelers) are both true.

## When to Use
When the lead guest's final intercity leg is a train **AND** the trip includes at least two people, and the shared evaluation process confirms this as the first applicable rule.

## Inputs / Expected Context
- Business trip itinerary with observations about:
  - Lead guest's final intercity transportation (condition b)
  - Number of travelers (condition f)
  - Other conditions (a, c, d, e) as needed for shared evaluation

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]
2. If the shared evaluation process identifies **b = true** (train travel) **AND** **f = true** (minimum two travelers) as the first applicable conditions in the sequence, select **Songting Hotel**.
3. If other conditions (a, c, d, e) are true first, follow the shared process's hotel mapping for those conditions.

## Verification
- Confirm the shared evaluation process checks conditions in the exact order a → b → c → d → e → f.
- Validate that **Songting Hotel** is selected only when **b = true** and **f = true** are the first applicable conditions in this sequence.

## Constraints / Guardrails
- The shared evaluation process must be used exclusively for hotel selection.
- **Songting Hotel** is only selected when **b = true** and **f = true** are the first true conditions in the sequence.

## Output
**Songting Hotel** if conditions **b = true** and **f = true** are the first applicable in the shared evaluation sequence; otherwise, follow the shared process's result.
