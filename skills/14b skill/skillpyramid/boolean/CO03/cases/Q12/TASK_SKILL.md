# Hierarchical Path-to-Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate file paths against a prioritized set of conditions to determine the correct team ownership label in the @example namespace.

## Possible Strategies
Evaluate path components in strict order: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check if any directory component is `generated`, `v2`, or `models` (conditions c/d/e) AND the filename ends with `.py` (condition f)
4. Default to `@example/core` if none apply

## Retrieved Lessons
- **hierarchical-path-team-assignment**: Prioritize evaluation of path patterns with explicit condition ordering
- **ordered-path-team-assignment**: Use prioritized condition checks for team assignment
- **CO-co03-h11**: Consider nested directory patterns like v2/custom/models

## Execution Checklist
1. **Parse the file path** into components: `sdk/src/payments/v2/custom/models/refund.py`
2. **Check condition a**: 
   - Does the directory immediately after `sdk/src/` equal `payments`? 
   - Yes → Assign `@example/payments` immediately
3. **Skip further checks** since condition a is satisfied first
4. **Finalize assignment**: `@example/payments`

## Cautions
- Conditions are evaluated in strict order: **a > b > (c/d/e + f)**
- `@example/payments` takes precedence over all other conditions when applicable
- Default to `@example/core` only when no other conditions are met

Current observations and environment feedback always override this skill.