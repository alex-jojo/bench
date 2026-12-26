---
name: HT-ht12-h01
description: |
  Use shared evaluation logic to select Songting Hotel when condition a is true.
---

# Hotel Selection for HT-ht12-h01

## Purpose
Delegate hotel selection to the shared evaluation framework, which maps condition a (meeting before 09:00) to Songting Hotel.

## When to Use
When the first meeting after check-in starts strictly before 09:00 (condition a is true) and hotel selection requires shared evaluation logic.

## Inputs / Expected Context
- Business trip itinerary with observations about:
  - Meeting time after check-in (condition a)
  - Lead guest's final intercity transportation (condition b)
  - Booking duration (condition c)
  - Hotel arrival time (condition d)
  - First visit status (condition e)
  - Number of travelers (condition f)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: condition a is true | provides: hotel selection based on first applicable condition]
2. The shared evaluation process will automatically select Songting Hotel when condition a is true, as this is the first applicable condition in the ordered sequence.

## Verification
- Confirm that the shared skill is invoked when condition a is true.
- Validate that Songting Hotel is selected when condition a is true, with no other conditions overriding it.
- Ensure that the evaluation order (a → b → c → d → e → f) is enforced by the shared skill.

## Constraints / Guardrails
- The evaluation order is managed entirely by the shared skill.
- This skill does not implement any condition evaluation logic directly.
- Only Songting Hotel is explicitly mapped in this skill's context, with other mappings handled by the shared skill.

## Output
Songting Hotel, selected when condition a is true according to the shared evaluation framework.
