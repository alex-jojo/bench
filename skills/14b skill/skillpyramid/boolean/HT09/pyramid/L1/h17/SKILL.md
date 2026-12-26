---
name: HT-ht09-h17
description: |
  **Provisional Skill for Future Cases** using shared condition evaluation
---

# Provisional Skill for Future Cases

## Purpose
Select the appropriate hotel based on the first true condition identified through sequential evaluation of predefined logical conditions using a shared evaluation workflow.

## When to Use
When determining hotel selection for a business trip based on ordered logical conditions (a, e AND d, b, c, etc.) that must be evaluated sequentially using a shared evaluation skill.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to condition identifiers (a, e AND d, b, c, default)

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: evaluating conditions | provides: first true condition identifier]
2. If the first true condition is **a** (meeting starts before 09:00), select **Yunbo Hotel**.
3. If the first true condition is **e AND d** (first visit + arrival after 22:00), select **Hechuan Hotel**.
4. If the first true condition is **b** (train arrival), select **Qinglan Hotel**.
5. If the first true condition is **c** (≥3 consecutive nights), select **Songting Hotel**.
6. If all conditions are false (default), select the fallback hotel (**Qinglan Hotel**).

## Verification
Confirm that the shared evaluation skill identifies the first true condition correctly in sequence [a, e AND d, b, c, default] and that the corresponding hotel is selected based on the condition mapping.

## Constraints / Guardrails
- Must strictly follow the ordered sequence [a, e AND d, b, c, default] for condition evaluation
- Hotel selection must match the condition identifier mapping
- Requires complete condition set (a-f) to be available
- Fallback hotel must be explicitly defined for default case

## Output
The selected hotel based on the first true condition in the sequence [a, e AND d, b, c, default]
