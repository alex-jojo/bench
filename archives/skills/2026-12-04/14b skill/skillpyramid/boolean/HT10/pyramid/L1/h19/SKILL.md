---
name: HT-ht10-h19
description: |
  **Condition-based hotel selection for d = true**
---

# Condition-based Hotel Selection for d = true

## Purpose
Determine the appropriate hotel selection when the lead guest arrives at or after 22:00 on the check-in date (d = true).

## When to Use
When evaluating business trip itineraries where the lead guest's arrival time meets the d = true condition (arrival at or after 22:00 on the check-in date).

## Inputs / Expected Context
- Trip itinerary details including check-in date/time, arrival time, and destination visit status
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel
- Lower-level condition evaluation logic for ordered condition checks

## Workflow
1. [reuse skill: condition-evaluation-logic | when: ordered condition checks | provides: hotel selection based on first true condition]
2. If the evaluation logic confirms d = true, select **Songting Hotel** as the required contract hotel
3. If d is false, proceed with the next condition in the evaluation sequence (e.g., e = true or f = true)

## Verification
Confirm that the selected hotel aligns with the first true condition in the evaluation sequence, with a special emphasis on d = true mapping to Songting Hotel when applicable.

## Constraints / Guardrails
- Only apply this rule when d = true is explicitly confirmed
- Do not override earlier conditions in the evaluation sequence
- Ensure the framework's ordered evaluation logic is used for consistent results

## Output
The selected hotel, which will be **Songting Hotel** when d = true, or another hotel based on the first true condition in the evaluation sequence.
