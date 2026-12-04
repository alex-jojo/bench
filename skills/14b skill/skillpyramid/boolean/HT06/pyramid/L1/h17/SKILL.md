---
name: HT-ht06-h17
description: |
  Select Qinglan Hotel if the lead guest's final intercity leg is a train and the party includes ≥2 people; otherwise, fallback to default hotel selection when all conditions are false.
---

# Hotel Selection for Train Travel with Party Size

## Purpose
Select Qinglan Hotel when the lead guest's final intercity leg is a train and the party includes at least two people, or fallback to the default hotel selection mechanism when all conditions are false.

## When to Use
When the lead guest's final intercity leg is a train (b) and the party includes ≥2 people (f), or when all six evaluation conditions (a, c, d, b, e, f) are false.

## Inputs / Expected Context
- Evaluation of conditions b (train as final leg) and f (≥2 travelers)
- Determination of whether all six conditions (a, c, d, b, e, f) are false

## Workflow
1. Confirm the lead guest's final intercity leg is a train (b) and the party includes at least two people (f).
2. If both are true, select Qinglan Hotel.
3. If not, check if all six conditions (a, c, d, b, e, f) are false.
4. If all conditions are false, [reuse skill: default-hotel-selection-when-all-conditions-false | when: all conditions false | provides: default hotel fallback]

## Verification
- Confirm condition b (train) and f (party size) are evaluated
- Validate that all six conditions are explicitly checked for the fallback scenario
- Ensure Qinglan Hotel is selected via either the primary condition or the fallback mechanism

## Constraints / Guardrails
- Only applies to train travel (b) and ≥2 travelers (f) for the primary condition
- Fallback to default hotel selection only when all six conditions are explicitly false
- Cannot override earlier-triggered conditions in the evaluation sequence

## Output
Qinglan Hotel (either via primary condition or default fallback)
