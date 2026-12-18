---
name: HT-ht03-h05
description: |
  Selects hotel based on meeting timing and trip conditions with train arrival reuse
---

# HT-ht03-h05: Hotel Selection with Train Arrival Reuse

## Purpose
Determines the appropriate hotel based on meeting timing (condition a) and trip conditions, incorporating train arrival logic from the broader skill.

## When to Use
- Condition a (meeting before 09:00) is true
- Trip includes at least two people (condition f)
- Train arrival (condition b) is false (flight used)

## Inputs / Expected Context
- Travel itinerary with intercity leg type (flight)
- Lead guest's arrival time and date
- Trip duration and other condition states (a, c, d, e, f)

## Workflow
1. Check if condition a (meeting before 09:00) is true
2. If true, [reuse skill: train-arrival-hotel-selector | when: condition b = true | provides: train arrival logic]
3. If condition a is false, evaluate subsequent conditions in order (c → d → e → f)
4. If all conditions are false, use default (Qinglan Hotel)

## Verification
- Confirm reuse of train-arrival logic when condition b = true
- Validate feedback ruling out Qinglan Hotel for condition a
- Ensure condition-specific overrides (e.g., c = true) do not override a = true

## Constraints / Guardrails
- Only applies when condition b = false (flight used)
- Maintains priority of condition a over other conditions
- Requires explicit flight intercity leg (excludes trains, buses, cars)
- Preserves feedback validation for condition a

## Output
- Hotel selection based on condition a or subsequent conditions
- Default (Qinglan Hotel) if all conditions are false
