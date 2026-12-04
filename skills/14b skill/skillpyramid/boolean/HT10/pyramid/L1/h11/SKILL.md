---
name: HT-ht10-h11
description: |
  **Condition-c-to-hotel-mapping**
---

Maps condition **c** (three consecutive nights) to **Qinglan Hotel** when true, as part of the condition-based hotel selection framework.

# Condition-c-to-Qinglan-Hotel Mapping

## Purpose
Define the hotel selection rule for condition **c** (three consecutive nights) in the condition-based hotel selection framework.

## When to Use
When the booking covers at least three consecutive nights (c = true), this rule maps to **Qinglan Hotel** as part of the ordered condition evaluation sequence.

## Inputs / Expected Context
- Trip itinerary with check-in date/time and stay duration
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel
- Lower-level skill `condition-evaluation-logic` for ordered condition checks

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition c is true | provides: hotel selection based on ordered conditions]
2. If condition **c** is true during evaluation, **Qinglan Hotel** is selected per this mapping rule.
3. This rule is evaluated in sequence with other conditions (a → b → c → d → e → f), with earlier conditions overriding later ones.

## Verification
Confirm that **Qinglan Hotel** is selected when condition **c** is true and no earlier conditions (a, b) are true. Validate against historical feedback confirming **c → Qinglan Hotel**.

## Constraints / Guardrails
- Only activates if condition **c** is true and no earlier conditions (a, b) are true
- Must be evaluated in the strict sequence a → b → c → d → e → f
- Does not override other condition-to-hotel mappings defined in sibling skills

## Output
**Qinglan Hotel** when condition **c** is true and no earlier conditions in the evaluation sequence are true.
