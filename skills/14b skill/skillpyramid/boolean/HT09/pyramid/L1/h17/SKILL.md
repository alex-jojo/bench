---
name: HT-ht09-h17
description: |
  Select Yunbo Hotel when condition **a** is true using shared evaluation logic
---

# Select Yunbo Hotel for Early Morning Meetings

## Purpose
Delegate hotel selection to the shared condition-evaluation mechanism when condition **a** (early morning meeting) is true.

## When to Use
When the first meeting starts strictly before 09:00 on the morning after check-in (condition **a** is true).

## Inputs / Expected Context
- Business trip itinerary with evaluated condition **a**
- Predefined mapping of condition **a** → Yunbo Hotel
- Access to the shared `evaluate-conditions-select-hotel` skill

## Workflow
1. [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation needed | provides: hotel selection logic]
2. Define condition-hotel mapping: { "a": "Yunbo Hotel" }
3. Execute shared evaluation workflow with this mapping
4. Return selected hotel from evaluation result

## Verification
- Confirm condition **a** was correctly identified as true
- Verify the shared skill returned "Yunbo Hotel" for condition **a**
- Ensure no other conditions were evaluated unnecessarily

## Constraints / Guardrails
- Only defines mapping for condition **a**
- Relies entirely on shared evaluation logic for order and defaults
- Does not handle other condition-hotel mappings

## Output
"Yunbo Hotel" when condition **a** is true, following shared evaluation rules
