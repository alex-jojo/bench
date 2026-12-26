---
name: HT-ht10-h12
description: |
  Selects Yunbo Hotel when lead guest arrives via high-speed train (condition `b = true`), leveraging shared priority rules for condition-a hotel selection
---

# HT-ht10-h12: High-Speed Train Hotel Selection

## Purpose
Selects Yunbo Hotel when the lead guest's intercity travel involves a high-speed train (condition `b = true`), leveraging shared priority rules for hotel selection.

## When to Use
When evaluating hotel options for a trip where the lead guest's intercity travel involves a high-speed train (condition `b = true`).

## Inputs / Expected Context
- Trip itinerary with check-in date and meeting schedule
- Lead guest's intercity travel details (train/flight/bus)
- Hotel options: Songting, Yunbo, Hechuan, Qinglan

## Workflow
1. Confirm condition `b = true` (lead guest arrives via high-speed train)
2. [reuse skill: condition-a-priority-rules | when: `b = true` | provides: priority-based hotel selection]
3. Return selected hotel from the prioritized list (Yunbo > Qinglan > Songting, Hechuan excluded)

## Verification
- Confirm lead guest's intercity travel is via high-speed train (b = true)
- Validate hotel selection follows shared priority rules (Yunbo > Qinglan > Songting)
- Ensure Hechuan Hotel is excluded when `b = true`

## Constraints / Guardrails
- Only applies when condition `b = true`
- Relies on condition-a priority rules for hotel selection
- Cannot resolve conflicts between conditions `d` and `b`

## Output
Selected hotel from: Yunbo (highest priority), Qinglan, Songting (Hechuan is excluded)
