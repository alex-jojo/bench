---
name: HT-ht06-h19
description: |
  Determines the correct hotel with condition-based exclusions
---

# Hotel Selection with Condition Exclusion

## Purpose
Selects the appropriate hotel by evaluating conditions and applying specific exclusions for certain scenarios.

## When to Use
When determining the required hotel for a business trip with specific condition-based exclusions.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation | when: conditions are evaluated | provides: first true condition's hotel]
2. If condition `a` (meeting before 09:00) is true, explicitly exclude **Yunbo Hotel** from consideration.
3. If `a` is true and **Yunbo Hotel** is excluded, select the next valid hotel based on the condition evaluation result.
4. If `a` is false, proceed with the hotel selected by the condition-evaluation skill.

## Verification
Confirm the selected hotel adheres to condition evaluation rules and excludes **Yunbo Hotel** when `a` is true.

## Constraints / Guardrails
- **Yunbo Hotel** is explicitly excluded only when `a` is true.
- Condition evaluation order must follow the shared sequence (a → b → c → d → e → f).
- The default hotel is only used when all conditions are false and exclusions do not apply.

## Output
The hotel selected based on condition evaluation and specific exclusions.
