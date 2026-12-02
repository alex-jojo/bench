---
name: ht-ht09-h03
description: |
  Hotel selection for instance H03 using shared condition evaluation logic
---

# Hotel Selection for Instance H03

## Purpose
Selects the appropriate hotel based on condition evaluation order and default logic for instance H03, leveraging shared condition-checking capabilities.

## When to Use
- Hotel selection requires condition-based prioritization for instance H03
- Multiple conditions (a, b, c) exist with defined evaluation order
- Default logic must be applied when all conditions fail

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option
- Instance-specific condition-to-hotel mappings

## Workflow
[reuse skill: condition-evaluation-order | when: conditions a, b, c are evaluated | provides: hotel selection]
1. Validate instance-specific condition-to-hotel mappings
2. Pass conditions and default hotel to shared evaluation logic
3. Return hotel selection result from the shared evaluation process

## Verification
- Confirm instance-specific mappings are validated before evaluation
- Validate that shared evaluation logic handles condition sequence (a → b → c)
- Ensure default logic applies when all conditions fail

## Constraints / Guardrails
- Must be used with properly validated instance-specific mappings
- Evaluation order is strictly enforced by the shared skill
- Default logic must be explicitly defined for this instance

## Output
- Selected hotel based on first true condition or default logic for instance H03
