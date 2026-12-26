---
name: ht-ht11-h06
description: |
  Selects Hechuan Hotel when the lead guest arrives via train (condition `b = true`), leveraging shared condition evaluation logic.
---

# HT-ht11-h06: Train Arrival Hotel Selection

## Purpose
Selects Hechuan Hotel when the lead guest arrives via train (including high-speed), leveraging shared condition evaluation logic.

## When to Use
- When the lead guest's intercity transport is a train
- When condition `b = true` is the first true condition in the evaluation sequence

## Inputs / Expected Context
- Trip itinerary details including intercity transport type (train)
- Access to shared condition evaluation logic
- Hotel options (Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition b | provides: train arrival check]
2. If condition `b = true` (train intercity leg):
   - Select **Hechuan Hotel**
3. Else:
   - Follow default hotel selection from condition-evaluation-logic

## Verification
- Confirm condition `b = true` for train arrival
- Validate hotel selection matches Hechuan Hotel for train intercity legs

## Constraints / Guardrails
- Requires condition-evaluation-logic to be available
- Only applies when `b = true` is the first true condition
- Preserves strict condition order from shared logic

## Output
**Hechuan Hotel** when the lead guest's intercity leg is a train (condition `b = true`)
