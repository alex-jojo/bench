---
name: HT-ht06-h17
description: |
  Selects Qinglan Hotel when the lead guest arrives by train (condition b = true)
---

# Hotel Selection for Train Arrivals

## Purpose
Selects Qinglan Hotel when the lead guest arrives by train (condition b = true).

## When to Use
When evaluating hotel options for a business trip where the lead guest's intercity leg is a train.

## Inputs / Expected Context
- Trip itinerary with intercity leg details
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation | when: train arrival | provides: condition-based hotel selection]
2. If condition b (train arrival) is the first true condition, select Qinglan Hotel as the required hotel.

## Verification
Confirm the selected hotel matches the first true condition's mapping in the task-specific rules, with priority given to condition b for train arrivals.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- The first true condition overrides all subsequent conditions.
- This skill assumes condition b is the first true condition when applicable.

## Output
The hotel selected based on the first true condition from the evaluation sequence, with Qinglan Hotel as the default for train arrivals.
