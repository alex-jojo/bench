---
name: condition-evaluation-hierarchy
description: |
  Abstract framework for selecting hotels based on condition priority and default fallback
---

# Condition Evaluation Hierarchy for Hotel Selection

## Purpose
Determine the appropriate hotel by evaluating conditions in a fixed priority order and applying a default when no conditions are met.

## When to Use
When selecting a hotel for a business trip with specific conditions (a, b, c, d, e, f) that must be evaluated in a defined sequence.

## Inputs / Expected Context
- A set of conditions (a, b, c, d, e, f) describing the trip itinerary
- A default hotel option
- A list of available hotels (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. Evaluate condition **a** (meeting before 09:00 on check-in day) first
2. If **a** is true, apply its associated hotel selection
3. If **a** is false, evaluate condition **b** (train arrival)
4. If **b** is true, apply its associated hotel selection
5. If **b** is false, evaluate condition **c** (three consecutive nights)
6. If **c** is true, apply its associated hotel selection
7. If all three conditions (a, b, c) are false, use the default hotel

## Verification
- Confirm the first true condition is applied
- Validate that the default is used when all three conditions are false
- Ensure hotel selection aligns with condition-specific mappings

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c)
- Default hotel is only used when all three conditions are false
- Condition-to-hotel mappings are defined in implementing skills

## Output
Selected hotel based on the first true condition or default fallback
