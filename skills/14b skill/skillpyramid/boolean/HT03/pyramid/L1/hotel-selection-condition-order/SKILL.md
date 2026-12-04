---
name: hotel-selection-condition-order
description: |
  Abstract pattern for evaluating conditions in sequence to select a contract hotel based on the first true condition.
---

# Hotel Selection Condition Order Pattern

## Purpose
Define the procedural schema for selecting a contract hotel by evaluating conditions in a strict order (a → b → c → d → e → f) and applying the first true condition, with a default fallback when all conditions fail.

## When to Use
When determining which hotel to select based on a set of ordered conditions related to a business trip itinerary.

## Inputs / Expected Context
- A business trip itinerary with details about check-in dates, arrival times, meeting schedules, travel modes, visit status, and group size.
- Four available hotels: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel.

## Workflow
1. Evaluate condition **a** (early meeting) first. If true, select the associated hotel.
2. If **a** is false, evaluate condition **b** (train travel). If true, select the associated hotel.
3. If **b** is false, evaluate condition **c** (three consecutive nights). If true, select the associated hotel.
4. If **c** is false, evaluate condition **d** (arrival after 22:00). If true, select the associated hotel.
5. If **d** is false, evaluate condition **e** (first visit). If true, select the associated hotel.
6. If **e** is false, evaluate condition **f** (group size ≥2). If true, select the associated hotel.
7. If all conditions are false, apply the default hotel selection.

## Verification
- Confirm that the first true condition in the sequence (a → b → c → d → e → f) was evaluated and applied.
- Ensure the default hotel is selected only when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the strict order a → b → c → d → e → f.
- The default hotel is used only when all six conditions are false.
- Specific hotel mappings for each condition are defined in lower-level skills.

## Output
A contract hotel selected based on the first true condition in the ordered sequence, or the default hotel if no conditions are met.
