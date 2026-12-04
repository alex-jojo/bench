---
name: HT-ht09-h13
description: |
  **Provisional Skill for Instance H13:**
---

# Provisional Skill for Instance H13

## Purpose
Determine the correct hotel for a business trip when condition **a** (early morning meeting) is true, delegating condition evaluation to a shared reusable mechanism.

## When to Use
When evaluating a business trip itinerary where the lead guest's first meeting after check-in starts before 09:00 (a = true), requiring **Songting Hotel** regardless of other conditions.

## Inputs / Expected Context
- A business trip itinerary with condition **a** evaluated as true
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Predefined condition evaluation order (a → b → c → d → e → f)

## Workflow
1. [reuse skill: evaluate-conditions-select-hotel | when: condition a is true | provides: hotel selection based on first applicable condition]
2. Confirm condition **a** is true (meeting starts before 09:00)
3. Map condition **a** to **Songting Hotel** in the shared evaluation mechanism
4. Return **Songting Hotel** as the selected option, overriding other conditions due to evaluation priority

## Verification
- Confirm condition **a** is true (e.g., meeting at 08:30)
- Verify the shared mechanism correctly identifies **a** as the first applicable condition
- Ensure **Songting Hotel** is selected without evaluating subsequent conditions

## Constraints / Guardrails
- Only applicable when condition **a** is explicitly true
- Evaluation order must follow the task structure (a first)
- Other condition-hotel mappings are handled by the shared skill

## Output
**Songting Hotel** selected based on condition **a** taking precedence in the evaluation sequence
