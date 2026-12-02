---
name: condition-order-hotel-selection
description: |
  Selects a hotel based on the first true condition from a prioritized list of criteria.
---

# Condition-Order Hotel Selection

## Purpose
Determines the appropriate hotel by evaluating conditions in a fixed priority order, selecting the first true condition to dictate the outcome.

## When to Use
- When hotel selection depends on a sequence of conditional checks
- When multiple criteria (meeting timing, transport type, stay duration, etc.) influence the decision
- When a default option exists for scenarios where all conditions are false

## Inputs / Expected Context
- A set of conditions (a, b, c, d, e, f) with defined evaluation criteria
- A list of hotel options
- A priority order for condition evaluation

## Workflow
1. Evaluate condition **a** (meeting before 09:00 on check-in day)
2. If false, evaluate condition **b** (train intercity leg)
3. If false, evaluate condition **c** (three consecutive nights)
4. If false, evaluate condition **d** (arrival after 22:00)
5. If false, evaluate condition **e** (first visit)
6. If false, evaluate condition **f** (multiple travelers)
7. If all conditions are false, use the default hotel option
8. Select the hotel associated with the first true condition

## Verification
- Confirm conditions are evaluated in the specified order
- Validate that the selected hotel corresponds to the first true condition
- Ensure the default option is used only when all conditions are false

## Constraints / Guardrails
- Conditions must be checked in the exact priority order (a → b → c → d → e → f)
- Each condition must have a clear, unambiguous evaluation criterion
- The first true condition must override subsequent conditions
- The default option should only apply when all conditions are explicitly false
- Hotel mappings must be defined in lower-level skills for specific condition-to-hotel relationships

## Output
- The hotel selected based on the first true condition from the prioritized list
- The default hotel if all conditions are false
