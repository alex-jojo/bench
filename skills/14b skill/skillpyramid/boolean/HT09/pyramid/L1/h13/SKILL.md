---
name: HT-ht09-h13
description: |
  Determine hotel selection by evaluating ordered conditions with shared logic
---

# Hotel Selection Based on First True Condition

## Purpose
Select the appropriate hotel by evaluating conditions in the sequence [a, e AND d, b, c, default] using a shared evaluation component.

## When to Use
When resolving hotel selection for a business trip itinerary with specific condition-based rules.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Hotel selection rules mapped to condition identifiers

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation needed | provides: first true condition identifier]
2. Map the identified condition to the corresponding hotel selection rule:
   - Condition a → Songting Hotel
   - Condition e AND d → Yunbo Hotel
   - Condition b → Hechuan Hotel
   - Condition c → Qinglan Hotel
   - Default → Songting Hotel
3. Return the selected hotel based on the condition mapping

## Verification
Confirm that:
- The shared evaluation component is called first
- The condition-to-hotel mapping aligns with the original rule set
- The final hotel selection matches the first true condition's designated option

## Constraints / Guardrails
- Must use the shared evaluation component for condition ordering
- Cannot override the default hotel selection mapping
- Requires complete condition set (a-f) to be available

## Output
The selected hotel name based on the first true condition in the sequence [a, e AND d, b, c, default]
