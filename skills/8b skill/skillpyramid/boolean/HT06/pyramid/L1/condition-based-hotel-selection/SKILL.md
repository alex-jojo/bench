---
name: condition-based-hotel-selection
description: |
  Selects a hotel based on the first true condition in the ordered sequence (a → b → c) or the default option.
---

# Condition-Based Hotel Selection

## Purpose
Determines the appropriate hotel by evaluating conditions in a specified priority order, selecting the first true condition's associated hotel or the default option.

## When to Use
- When evaluating a business trip itinerary with specific conditions (a, b, c, d, e, f)
- When selecting a hotel from a predefined set (Songting, Yunbo, Hechuan, Qinglan)

## Inputs / Expected Context
- Trip itinerary details including meeting times, arrival methods, stay duration, and group size
- Condition status for a (meeting time), b (intercity transport), c (stay duration), d (arrival time), e (first visit), f (group size)

## Workflow
1. Evaluate condition **a** (meeting starts strictly before 09:00 on the day after check-in). If true, select the hotel associated with **a**.
2. If **a** is false, evaluate condition **b** (train arrival). If true, select the hotel associated with **b**.
3. If **b** is false, evaluate condition **c** (three consecutive nights). If true, select the hotel associated with **c**.
4. If all three conditions are false, use the default hotel selection based on remaining factors (arrival time, first visit, group size).

## Verification
- Confirm the first true condition in the evaluation order
- Validate that the selected hotel aligns with the condition's mapped option or the default rule

## Constraints / Guardrails
- Conditions must be evaluated in the exact order: a → b → c → default
- No condition overrides another unless explicitly defined in the mapping
- The default option must be explicitly defined for scenarios where all conditions fail

## Output
- Selected hotel from the set: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
