---
name: train-arrival-hotel-selection
description: |
  Selects Hechuan Hotel when the lead guest arrives by intercity train (condition b = true) using the shared condition evaluation framework.
---

# Train Arrival Hotel Selection

## Purpose
Selects **Hechuan Hotel** when the lead guest's intercity travel to the destination city involves a train (condition b = true), leveraging the shared condition evaluation framework.

## When to Use
- When evaluating hotel options for trips where the lead guest arrives by train
- When condition b (train intercity leg) is true and no higher-priority condition (a-f) overrides the selection

## Inputs / Expected Context
- Trip itinerary details including intercity transport type (train, flight, bus, or car)
- Lead guest's arrival method and timing
- Task-specific hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition b = true | provides: Hechuan Hotel selection]
2. Confirm condition b is true (train intercity leg) and no earlier condition (a-f) overrides the selection
3. Return **Hechuan Hotel** as the required accommodation

## Verification
- Validate that condition b is true and no earlier condition (a-f) overrides the selection
- Confirm the hotel selection matches the mapped outcome for condition b

## Constraints / Guardrails
- Only applicable when condition b = true and higher-priority conditions are false
- Does not override condition-evaluation-logic's strict priority order (a > b > c > d > e > f)
- Requires accurate identification of intercity transport type (train vs. non-train)

## Output
**Hechuan Hotel** when condition b = true and no higher-priority condition is met
