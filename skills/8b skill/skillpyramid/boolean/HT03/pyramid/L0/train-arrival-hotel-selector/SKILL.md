---
name: train-arrival-hotel-selector
description: |
  Selects hotel based on train arrival priority and condition overrides
---

# Train Arrival Hotel Selector

## Purpose
Determines the appropriate hotel when the lead guest arrives via train, prioritizing train arrival over other conditions while incorporating condition-specific overrides.

## When to Use
- Lead guest arrives via train (high-speed or conventional)
- Condition b = true (train arrival)
- Other conditions (a, c, d, e, f) are false or not evaluated first

## Inputs / Expected Context
- Travel itinerary with intercity leg type (train)
- Lead guest's arrival time and date
- Trip duration and other condition states (a, c, d, e, f)

## Workflow
1. Check if intercity leg is a train (condition b = true)
2. If true, select **Yunbo Hotel** immediately (per Yunbo-Hotel-Train-Arrival)
3. If multiple conditions are true, prioritize b over a, c, d, e, f
4. If b is false, evaluate subsequent conditions in order (a → c → d → e → f)
5. If all conditions are false, use default (Songting Hotel)

## Verification
- Confirm selection of Yunbo Hotel when train arrival (b = true) is the first true condition
- Validate feedback ruling out other hotels for train arrivals
- Ensure condition-specific overrides (e.g., c = true) do not override b = true

## Constraints / Guardrails
- Only applies when b = true (train arrival)
- Does not handle condition d (arrival after 22:00) or e (first visit) directly
- Requires explicit train intercity leg (excludes buses, flights, cars)
- Maintains priority of b = true over other conditions

## Output
- **Yunbo Hotel** when b = true
- **Songting Hotel** as default if all conditions are false
