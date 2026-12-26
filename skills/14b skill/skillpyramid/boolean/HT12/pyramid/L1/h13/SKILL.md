---
name: HT-ht12-h13
description: |
  Determine hotel selection for train arrivals after 22:00 with first-time visitors using shared evaluation logic.
---

# Hotel Selection for Train Arrival + Late Check-In

## Purpose
Apply the shared condition-evaluation process to select the correct hotel when the lead guest arrives after 22:00 on check-in date (d = true) and uses a train for intercity travel (b = true), while ensuring first-time visitors (e = true) with two travelers (f = true) receive the correct mapping.

## When to Use
When the lead guest's final intercity leg is a train (b = true), arrival is at or after 22:00 (d = true), and the trip involves a first-time visit (e = true) with two or more people (f = true).

## Inputs / Expected Context
- Observations confirming:
  - b = true (train used for final intercity leg)
  - d = true (arrival at or after 22:00 on check-in date)
  - e = true (first visit to destination)
  - f = true (at least two travelers)
  - a = false (meeting after 09:00)
  - c = false (booking duration < 3 nights)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: evaluating hotel selection | provides: hotel name based on condition priority]
2. Confirm that the evaluation correctly prioritizes condition b (train arrival) and d (late check-in) in this scenario.
3. Validate that the selected hotel aligns with the mapping rules for (b = true AND d = true) combinations.

## Verification
- Ensure the shared evaluation process correctly applies the condition order (a → b → c → d → e → f).
- Validate that the hotel selected for (b = true AND d = true) aligns with the correct mapping (not Qinglan Hotel).
- Confirm the default hotel (Qinglan) is only used when all conditions are false.

## Constraints / Guardrails
- Do not assume Qinglan Hotel is correct for (b AND d) combinations.
- Ensure the shared evaluation process is used exclusively for hotel selection.
- Maintain the original constraint that the lead guest's first visit (e = true) must be considered in the evaluation.

## Output
The hotel name (Songting, Yunbo, Hechuan, or Qinglan) selected by the shared evaluation process based on the first true condition in the priority sequence.
