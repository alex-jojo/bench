---
name: HT-ht10-h12
description: |
  Maps condition **b** (train arrival) to **Yunbo Hotel** in the condition-based hotel selection framework.
---

# Train Arrival to Yunbo Hotel Mapping

## Purpose
Define the hotel selection rule for condition **b** (lead guest arrives by train) within the ordered condition evaluation framework.

## When to Use
When evaluating condition **b** in the sequence of six conditions (a-f) for hotel selection, specifically when the lead guest's final intercity leg is by train (including high-speed or conventional passenger trains).

## Inputs / Expected Context
- Trip itinerary with arrival details (travel mode, check-in date/time)
- Access to the condition-evaluation-logic skill for ordered condition checking
- Predefined hotel options including Yunbo Hotel

## Workflow
1. [reuse skill: condition-evaluation-logic | when: evaluating condition b | provides: ordered condition check]
2. If condition **b** is true (lead guest arrives by train), return **Yunbo Hotel** as the required selection
3. If condition **b** is false, pass control to the next condition in the evaluation sequence (c → d → e → f → default)

## Verification
Confirm that when condition **b** is true (train arrival), the framework correctly selects **Yunbo Hotel** before evaluating subsequent conditions. Validate against test cases with train arrivals and conflicting conditions.

## Constraints / Guardrails
- Only applies to condition **b** evaluation
- Must be evaluated before conditions c, d, e, f
- Does not handle any other conditions or hotel mappings
- Requires the condition-evaluation-logic skill to be available

## Output
Returns **Yunbo Hotel** when condition **b** is true, or passes control to the next condition if false.
