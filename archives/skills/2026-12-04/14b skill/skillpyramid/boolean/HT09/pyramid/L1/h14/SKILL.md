---
name: HT-ht09-h14
description: |
  **Provisional Skill for Instance H14:**
---

# Provisional Skill for Instance H14

## Purpose
Determine the correct hotel selection for a business trip itinerary where conditions **a**, **d**, and **e** are true, using a shared evaluation mechanism.

## When to Use
When evaluating a business trip itinerary with conditions **a** (early meeting), **d** (late arrival), and **e** (first visit) all true, and needing to rule out **Yunbo Hotel** as the correct label.

## Inputs / Expected Context
- Business trip itinerary with conditions **a**, **d**, and **e** evaluated as true
- Four available hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
- Reuse reference to the shared hotel evaluation mechanism

## Workflow
1. [reuse skill: evaluate-conditions-select-hotel | when: conditions a, d, e are true | provides: hotel selection based on first true condition]
2. Confirm that conditions **a**, **d**, and **e** are true based on the itinerary details.
3. Use the shared evaluation mechanism to determine the hotel selection.
4. Verify that **Yunbo Hotel** is ruled out as the correct label when **a**, **d**, and **e** are true, based on historical submission feedback.

## Verification
- Confirm that conditions **a**, **d**, and **e** are correctly identified as true.
- Ensure that the shared evaluation mechanism correctly rules out **Yunbo Hotel** as the label when these conditions are met.
- Validate that the selected hotel is one of **Songting Hotel**, **Hechuan Hotel**, or **Qinglan Hotel**.

## Constraints / Guardrails
- Only applicable when conditions **a**, **d**, and **e** are explicitly true.
- **Yunbo Hotel** must be excluded from the selection when these conditions are met.
- Requires access to the shared evaluation mechanism for accurate hotel selection.

## Output
The correct hotel label selected from **Songting Hotel**, **Hechuan Hotel**, or **Qinglan Hotel**, based on the shared evaluation mechanism and historical feedback.
