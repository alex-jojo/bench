---
name: ht-ht09-h13
description: |
  Excludes Yunbo Hotel when condition a is true using standardized evaluation order
---

# HT-ht09-h13: Yunbo Hotel Exclusion for Condition a

## Purpose
Specifies that when condition **a** (meeting before 09:00 post-check-in) is true, "Yunbo Hotel" is excluded using the standardized condition evaluation framework.

## When to Use
- Condition **a** is true
- Hotel selection must exclude "Yunbo Hotel" for this scenario
- Condition evaluation order must be enforced

## Inputs / Expected Context
- Condition **a** status (true/false)
- Condition evaluation order reference
- Default hotel option
- Hotel selection criteria mappings

## Workflow
1. [reuse skill: condition-evaluation-order | when: condition a is true | provides: ordered condition check]
2. If condition **a** is true, exclude "Yunbo Hotel" from consideration
3. Execute condition **b** or **c** evaluation as per the shared logic workflow
4. Apply default logic if all conditions fail

## Verification
- Confirm "Yunbo Hotel" exclusion when condition **a** is true
- Validate integration with the standardized condition evaluation process
- Ensure proper fallback to default logic when conditions fail

## Constraints / Guardrails
- Only applicable when condition **a** is explicitly true
- Must be used with the condition-evaluation-order skill
- Does not override other condition-specific rules
- Requires valid condition-to-hotel mappings for downstream evaluation

## Output
- Hotel selection excluding "Yunbo Hotel" for condition **a** cases
- Proceeds with condition **b** or **c** evaluation as per shared logic
