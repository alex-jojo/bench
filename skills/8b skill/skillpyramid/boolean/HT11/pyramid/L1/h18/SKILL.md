---
name: HT-ht11-h18
description: |
  Determines hotel selection when lead guest arrives via train (b = true) and stay spans three consecutive nights (c = true)
---

# Hotel Selection for Train Arrival with Consecutive Nights

## Purpose
Selects a hotel when the lead guest arrives via train (b = true) and the trip includes three consecutive nights (c = true).

## When to Use
When the lead guest's intercity travel is via train (b = true) and the stay duration meets three consecutive nights (c = true).

## Inputs / Expected Context
- Trip itinerary with conditions a, b, c, d, e, f
- Lead guest's intercity travel method (train)
- Stay duration of three consecutive nights

## Workflow
[reuse skill: condition-evaluation-order | when: conditions need prioritized checking | provides: a → b → c evaluation sequence]
1. Evaluate conditions in sequence (a → b → c) using condition-evaluation-order
2. If condition `b` (train intercity arrival) is the first true condition, proceed with train-specific selection logic
3. The correct hotel for `b` is not Songting Hotel (confirmed by feedback)
4. Final selection between Yunbo Hotel and other options remains unresolved

## Verification
Confirm the hotel selection aligns with the train arrival condition (b = true) and three-night stay (c = true).

## Constraints / Guardrails
- Must follow the a → b → c evaluation order
- Cannot override condition priority
- Default selection only applies if all conditions are false

## Output
Hotel selected based on train arrival (b = true) and three-night stay (c = true)
