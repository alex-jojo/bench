---
name: HT-ht08-h20
description: |
  Select hotel based on first true condition (a, b, c, d) in order. Prioritizes condition d (arrival after 22:00) when applicable.
---

# Hotel Selection with Condition Priority

## Purpose
Select the appropriate hotel based on the first true condition (a, b, c, d) in order. Prioritizes condition d (arrival after 22:00) when applicable.

## When to Use
- When evaluating hotel selection based on business trip conditions
- When the lead guest's arrival method, meeting time, or stay duration meet specific criteria

## Inputs / Expected Context
- Condition a (meeting before 09:00)
- Condition b (train arrival)
- Condition c (three consecutive nights)
- Condition d (arrival after 22:00)
- Condition e (first visit)
- Condition f (multiple guests)

## Workflow
[reuse skill: hotel-selection-condition-priority | when: evaluating hotel selection | provides: condition-based hotel selection]
1. Evaluate conditions in order: a → b → c → d
2. The shared skill automatically handles condition prioritization and hotel selection based on the first true condition
3. If condition d (arrival after 22:00) is true, Qinglan Hotel is selected
4. If none of the conditions are true, default to Qinglan Hotel

## Verification
- Confirm the first true condition in the evaluation order
- Validate the corresponding hotel selection matches the condition
- Ensure the default is used when all conditions are false

## Constraints / Guardrails
- Prioritize condition d (arrival after 22:00) when applicable
- Ensure condition a (meeting time) is evaluated before condition b
- Maintain compatibility with other conditions (c, d, e, f) when applicable

## Output
Hotel selection based on first true condition (a, b, c, d) or default (Qinglan Hotel)
