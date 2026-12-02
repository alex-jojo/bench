---
name: HT-ht01-h05
description: |
  **Skill:**
---

Selects **Qinglan Hotel** when condition **a** is true, using a reusable condition evaluation framework.

# Hotel Selection for Early Meeting Scenario

## Purpose
Apply hotel selection logic when the first meeting starts strictly before 09:00 on the morning after check-in (condition **a**).

## When to Use
When condition **a** is explicitly true and no higher-priority conditions (a > d > e > c > b > f) have been evaluated.

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) defined
- Access to the `evaluate-conditions-for-hotel-selection` skill
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: evaluating conditions | provides: first true condition]
2. If the result is **a** (meeting before 09:00), select **Qinglan Hotel**
3. For any other condition result, output "Unresolved" (hotel mapping unspecified for this scenario)

## Verification
- Confirm condition evaluation order (a > d > e > c > b > f) is delegated to the shared skill
- Validate Qinglan Hotel is selected only when **a** is the first true condition
- Ensure "Unresolved" is returned for other condition results

## Constraints / Guardrails
- Only applies hotel mapping for condition **a**
- Does not handle other condition-to-hotel mappings
- Requires explicit condition evaluation before applying this rule

## Output
**Qinglan Hotel** if condition **a** is first true; "Unresolved" otherwise
