---
name: ht-ht09-h08
description: |
  Hotel selection based on condition evaluation order and default logic
---

## Purpose
Selects a hotel based on condition evaluation order and default logic using a reusable condition-checking process.

## When to Use
- Hotel selection requires condition-based prioritization
- Multiple conditions (a, b, c) exist with defined evaluation order
- Default logic must be applied when all conditions fail

## Inputs / Expected Context
- Condition a status (meeting before 09:00 post-check-in)
- Condition b status (train intercity leg)
- Condition c status (three consecutive nights)
- Default hotel option
- Condition-to-hotel mapping rules

## Workflow
[reuse skill: condition-evaluation-order | when: conditions a/b/c need evaluation | provides: ordered condition checking]
1. Evaluate conditions a, b, and c in sequence using the referenced skill
2. Use the selected hotel from the condition evaluation result
3. If no conditions apply, use the default hotel option

## Verification
- Confirm condition evaluation order (a → b → c)
- Validate default logic application when all conditions fail
- Ensure no condition overrides another in the sequence

## Constraints / Guardrails
- Must be used with condition-to-hotel mappings
- Evaluation order cannot be modified without revalidation
- Default logic must be explicitly defined for each use case

## Output
- Selected hotel based on first true condition or default logic
