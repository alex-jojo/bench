---
name: HT-ht07-h06
description: |
  Selects **Songting Hotel** when the lead guest's final intercity leg is a train (condition b = true), using the standardized condition evaluation process.
---

# HT-ht07-h06: Train Arrival Hotel Selection

## Purpose
Selects **Songting Hotel** when the lead guest's final intercity leg is a train (condition b = true), using the standardized condition evaluation process.

## When to Use
When evaluating hotel selection for trips where the lead guest arrives via train, prioritizing condition b over other conditions.

## Inputs / Expected Context
- Trip itinerary data including intercity travel mode (train, flight, bus, or car)
- Condition b: Train intercity leg (true for train, false for flight/bus/car)
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation-process | when: condition b = true | provides: hotel selection]
2. If condition b is true, return **Songting Hotel** as the selected option.

## Verification
Confirm that **Songting Hotel** is selected when condition b is true, and the evaluation process correctly prioritizes condition b over other conditions.

## Constraints / Guardrails
- Only applies when condition b is true.
- Delegates to the standardized condition evaluation process for consistency.
- Does not override other conditions when they are also true.

## Output
**Songting Hotel** (when condition b = true)
