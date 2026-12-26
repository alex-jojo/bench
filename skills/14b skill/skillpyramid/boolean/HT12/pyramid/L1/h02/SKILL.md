---
name: HT-ht12-h02
description: |
  **Provisional Skill for Instance H02**
---

Use shared condition evaluation to confirm that when **a (early meeting)** and **b (train arrival)** are both true, the hotel is not Songting Hotel. This case relies on the shared evaluation logic to resolve the correct mapping.

# Provisional Skill for Instance H02

## Purpose
Validate that the shared condition-evaluation logic correctly identifies hotels for scenarios where conditions a and b are true, excluding Songting Hotel.

## When to Use
When verifying that the shared evaluation logic correctly maps the combination of condition a (early meeting) and condition b (train arrival) to a hotel other than Songting Hotel.

## Inputs / Expected Context
- A business trip itinerary where:
  - Condition a (early meeting) is true (meeting starts before 09:00 the day after check-in).
  - Condition b (train arrival) is true (lead guest's final intercity leg is a train).
  - All six facts (a-f) are true.
  - The first true condition (a AND b) is evaluated before default logic applies.

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: hotel selection | provides: hotel mapping based on condition order]
2. Confirm that the shared evaluation logic returns a hotel name (Yunbo, Hechuan, or Qinglan) and explicitly excludes Songting Hotel when conditions a and b are true.

## Verification
- Ensure the shared skill evaluates conditions in the strict order a → b → c → d → e → f.
- Confirm the first true condition is (a AND b) and that the selected hotel is not Songting.
- Validate that the default hotel (Qinglan) is not used in this case.

## Constraints / Guardrails
- The shared evaluation logic must not skip or reorder conditions.
- The hotel mapping for (a AND b) must explicitly exclude Songting Hotel.
- The default hotel (Qinglan) is only used when no conditions are met.

## Output
A hotel name (Yunbo, Hechuan, or Qinglan) selected by the shared evaluation logic, excluding Songting Hotel when conditions a and b are true.
