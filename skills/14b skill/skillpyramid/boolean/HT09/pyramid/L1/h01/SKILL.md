---
name: HT-ht09-h01
description: |
  **Provisional Skill for This Instance**
---

# Hotel Selection for HT-ht09-h01

## Purpose
Select the appropriate hotel by evaluating conditions in a specific order using a shared atomic skill and applying rule-based mappings.

## When to Use
When determining the hotel for a business trip based on the lead guest's travel details and meeting schedule.

## Inputs / Expected Context
- Boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to condition identifiers

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: evaluating conditions | provides: first true condition identifier]
2. If the first true condition is **e AND d** (first visit + arrival after 22:00), select **Qinglan Hotel**.
3. If the first true condition is **b** (train travel), select **Yunbo Hotel**.
4. If the first true condition is **a** (meeting starts before 09:00), select **Hechuan Hotel**.
5. If none of the above apply, default to **Songting Hotel**.

## Verification
Confirm that the shared skill correctly identifies the first true condition in the order [a, e AND d, b, c, default] and that the hotel selection aligns with the mapped rules.

## Constraints / Guardrails
- Requires full condition set (a-f) to be available
- Does not handle conditions outside the defined mapping (e.g., c)
- Assumes **Hechuan Hotel** is the fallback for condition **a** when not explicitly defined in source rules

## Output
The selected hotel name from ["Songting Hotel", "Yunbo Hotel", "Hechuan Hotel", "Qinglan Hotel"]
