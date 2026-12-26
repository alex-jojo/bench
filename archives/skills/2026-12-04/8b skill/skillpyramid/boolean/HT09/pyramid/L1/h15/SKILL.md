---
name: ht-ht09-h15
description: |
  Excludes Yunbo Hotel when condition a is true, leveraging shared condition evaluation logic
---

# Yunbo Hotel Exclusion Rule

## Purpose
Eliminates Yunbo Hotel as a valid option when condition a is met, leveraging shared condition evaluation logic

## When to Use
- Hotel selection scenarios where condition a is true
- When feedback explicitly rules out Yunbo Hotel under condition a
- As part of multi-condition evaluation workflows

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition evaluation results from shared logic
- Default hotel option

## Workflow
1. [reuse skill: condition-evaluation-order | when: "hotel selection requires condition evaluation" | provides: "ordered condition checking"]
2. If condition a is true, exclude Yunbo Hotel from possible selections
3. Return hotel determined by shared evaluation logic

## Verification
- Confirm Yunbo Hotel is excluded when condition a is true
- Validate condition evaluation order is maintained
- Ensure exclusion rule doesn't interfere with other condition mappings

## Constraints / Guardrails
- Only applicable when condition a is explicitly true
- Must be used with complete condition-to-hotel mappings
- Does not override default logic from shared evaluation

## Output
- Hotel selection result with Yunbo Hotel excluded under condition a
