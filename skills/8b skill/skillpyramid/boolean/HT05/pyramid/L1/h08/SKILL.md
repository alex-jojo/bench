---
name: ht05-h08-hotel-selection
description: |
  Selects the correct hotel by leveraging the standardized condition evaluation process to determine the first true condition's mapping.
---

# Hotel Selection Based on Conditions

## Purpose
Selects the correct hotel by leveraging the standardized condition evaluation process to determine the first true condition's mapping.

## When to Use
When choosing a hotel based on the evaluation of conditions a, b, c, d, e, f in sequence, with a default option if all conditions are false.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f evaluated in order.
- A default hotel option for when all conditions are false.

## Workflow
[reuse skill: condition-evaluation-process | when: conditions a, b, c, d, e, f are evaluated | provides: hotel selection based on first true condition]

## Verification
Confirm that the condition evaluation process correctly identifies the first true condition and applies its mapped hotel. Validate that the default is used only when all conditions are false.

## Constraints / Guardrails
- Relies on the standardized condition evaluation process for sequential condition checking.
- No overrides allowed; the first true condition determines the selection.
- The default hotel is only used if all conditions are false.

## Output
The selected hotel based on the first true condition or the default option.
