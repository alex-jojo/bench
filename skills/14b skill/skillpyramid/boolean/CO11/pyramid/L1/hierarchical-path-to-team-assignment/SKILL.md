---
name: hierarchical-path-to-team-assignment
description: |
  Evaluate file path components in prioritized order to determine team ownership based on directory patterns and metadata
---

# Hierarchical Path-to-Team Assignment

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and metadata in a prioritized hierarchy

## When to Use
When mapping file paths to team ownership in a codebase with structured directory patterns

## Inputs / Expected Context
- File path string
- Directory component analysis capabilities
- File metadata inspection capabilities

## Workflow
1. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
   - Assign `@example/payments` if true
2. Check if path starts with `sdk/tests/` (condition b)
   - Assign `@example/quality` if true
3. Check for any directory component containing `generated`, `v2`, or `models` (conditions c/d/e)
   - Assign `@example/sdk-tooling` if true
4. Check if file ends with `.py` (condition f)
   - Assign `@example/core` if true
5. Default to `@example/core` if no conditions match

## Verification
Confirm that the first matching condition in the evaluation hierarchy determines the team label, with higher priority conditions overriding lower ones

## Constraints / Guardrails
- Evaluation order is strictly hierarchical (a > b > c/d/e > f)
- No condition should be evaluated after a higher priority condition matches
- Default assignment only applies when no other conditions are met

## Output
Team label from [@example/payments, @example/quality, @example/sdk-tooling, @example/core] based on hierarchical condition matching
