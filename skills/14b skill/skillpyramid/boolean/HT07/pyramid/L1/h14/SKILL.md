---
name: HT-ht07-h14
description: |
  Select Hechuan Hotel when b (train) AND f (party size ≥ 2) are true, with fallback to default Qinglan Hotel when all conditions (a-f) are false.
---

# Hotel Selection for HT-ht07-h14

## Purpose
Determine the appropriate hotel selection based on specific conditions related to intercity travel, party size, and default fallback rules.

## When to Use
This skill is used when evaluating hotel selection for a business trip itinerary where the lead guest's final intercity leg is a train and the party includes at least two people.

## Inputs / Expected Context
- Conditions a (meeting time), d (arrival time), e (first visit), and c (nights) must be evaluated in sequence.
- Conditions b (train) and f (party size ≥ 2) must be explicitly true for Hechuan Hotel selection.
- If all six conditions (a-f) are false, the default Qinglan Hotel selection applies.

## Workflow
1. Check if condition a (meeting starts before 09:00) is true. If yes, select Songting Hotel.
2. Check if condition d (arrival after 22:00) AND e (first visit) are true. If yes, select Hechuan Hotel.
3. Check if condition b (train) AND f (party size ≥ 2) are true. If yes, select Hechuan Hotel.
4. If none of the above conditions are met, [reuse skill: default-qinglan-hotel-selection | when: all conditions false | provides: default Qinglan Hotel selection].

## Verification
- Confirm that conditions a, d, e, b, and f are evaluated in the correct order.
- Ensure that Hechuan Hotel is selected only when b AND f are true.
- Validate that the default Qinglan Hotel is selected via the reuse reference when all six conditions are false.

## Constraints / Guardrails
- This skill assumes the evaluation order a → d/e → b/f → default.
- The reuse reference to default-qinglan-hotel-selection is only triggered when all six conditions are false.
- No other conditions (e.g., c) override the evaluation sequence in this rule.

## Output
- Hechuan Hotel is selected when b AND f are true.
- Qinglan Hotel is selected via the reuse reference when all six conditions (a-f) are false.
