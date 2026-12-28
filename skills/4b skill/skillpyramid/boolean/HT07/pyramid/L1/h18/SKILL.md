---
name: HT-ht07-h18
description: |
  Evaluates hotel selection for a one-night trip with a flight arrival and meeting on the day after check-in, using condition a and reuse of the hotel-selection-condition-evaluation skill.
---

# HT-ht07-h18: One-Night Flight Scenario

## Purpose
Determine the contract hotel for a one-night trip with a flight arrival and meeting on the day after check-in, using condition a and the hotel-selection-condition-evaluation skill.

## When to Use
When the lead guest has a flight arrival, a meeting on the day after check-in, and the meeting starts strictly before 09:00 (condition a is true).

## Inputs / Expected Context
- Flight arrival
- Meeting time: 08:45 on the day after check-in
- Condition a: Meeting time < 09:00
- Condition b: Train intercity leg (false for flight)
- Condition c: At least three nights (false for one-night trip)
- Condition d: Arrival after 22:00 (true)
- Condition e: First visit (true)
- Condition f: At least two people (false)

## Workflow
1. Check if condition a is true (meeting time < 09:00). If true, [reuse skill: hotel-selection-condition-evaluation | when: condition a is true | provides: hotel selection based on conditions].
   - If false: Proceed to evaluate conditions b, c, d, e, f in order.
2. If condition a is true and no higher-priority conditions override, delegate to the hotel-selection-condition-evaluation skill for full condition evaluation.
3. If condition a is false, evaluate conditions b, c, d, e, f in order. Use the first true condition's hotel.
4. If all conditions are false, default to "Qinglan Hotel".

## Verification
- Confirm meeting time is strictly before 09:00
- Validate that the hotel-selection-condition-evaluation skill is applied when condition a is true
- Ensure no higher-priority conditions (b, c, d, e, f) override the reuse of the hotel-selection-condition-evaluation skill
- Check that the correct hotel is selected based on the first true condition or default

## Constraints / Guardrails
- Only apply the hotel-selection-condition-evaluation skill when condition a is true and not overridden by other conditions
- Preserve the original condition evaluation order (a → b → c → d → e → f)
- Do not conflict with other condition-based hotel selections
- Ensure the reuse reference is only triggered when condition a is explicitly true

## Output
"Songting Hotel" if condition a is true and not overridden; otherwise, the hotel selected based on the first true condition or default
