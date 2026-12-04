---
name: HT-ht10-h02
description: |
  Define hotel selection rule for condition **a** (early meeting time) in the condition evaluation framework.
---

# Condition-a-to-Songting-Hotel Mapping

## Purpose
Specify that when condition **a** (lead guest's first meeting after check-in starts before 09:00) is true, **Songting Hotel** is the required selection.

## When to Use
When evaluating business trip itineraries and condition **a** is determined to be true through the structured condition evaluation process.

## Inputs / Expected Context
- Trip itinerary details (check-in date/time, meeting schedule)
- Confirmation that condition **a** has been evaluated as true by the condition-evaluation-logic

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition **a** is true | provides: hotel selection based on ordered condition checks]
2. If condition **a** is confirmed true through the shared evaluation framework, return **Songting Hotel** as the selected hotel.

## Verification
Confirm that when condition **a** is true, the evaluation logic correctly selects **Songting Hotel** as the first applicable option in the ordered sequence.

## Constraints / Guardrails
- This skill only defines the hotel mapping for condition **a**; evaluation logic is delegated to the shared framework
- Must be used exclusively within the context of the condition-evaluation-logic workflow
- Cannot override the strict evaluation order (a → b → c → d → e → f)

## Output
Hotel selection of **Songting Hotel** when condition **a** is true, as determined by the condition-evaluation-logic.
