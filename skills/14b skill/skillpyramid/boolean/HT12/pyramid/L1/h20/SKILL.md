---
name: HT-ht12-h20
description: |
  Map condition a (early meeting after check-in) to Songting Hotel via shared evaluation framework
---

# Hotel Selection Mapping for Early Meeting Condition

## Purpose
Define the hotel selection rule for condition a (meeting starts strictly before 09:00 on the morning after check-in) by delegating evaluation to the shared condition framework.

## When to Use
When evaluating business trip itineraries where condition a (early meeting after check-in) is the first applicable condition in the evaluation sequence.

## Inputs / Expected Context
- Business trip itinerary with:
  - Check-in date and meeting time
  - Lead guest's travel details
  - Booking duration
  - Hotel arrival time
  - First visit status
  - Number of travelers

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: condition a is true | provides: hotel selection based on ordered conditions]
2. The shared evaluation framework will automatically select Songting Hotel when condition a is true.
3. If condition a is false, the shared framework will proceed to evaluate conditions b through f in sequence.

## Verification
- Confirm the shared evaluation framework is used for all condition checks.
- Validate Songting Hotel is selected when condition a is true.
- Ensure the evaluation sequence (a → b → c → d → e → f) is preserved.

## Constraints / Guardrails
- Evaluation order is enforced by the shared framework.
- This skill only defines the hotel mapping for condition a.
- Default hotel (Qinglan) is used only when all conditions are false.

## Output
Songting Hotel when condition a is true, otherwise result of shared evaluation framework.
