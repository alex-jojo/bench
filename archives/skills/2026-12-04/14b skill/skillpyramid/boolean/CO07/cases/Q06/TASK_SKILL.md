# Hierarchical Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine code ownership for files in a monorepo by evaluating file paths against a structured condition hierarchy, prioritizing specific directory patterns and file types.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. If not, check if the path starts with `sdk/tests/` (condition b)
3. If not, check if the path contains `generated`, `v2`, or `models` **and** ends with `.py` (conditions c/d/e + f)
4. Default to `@example/core` if none of the above apply

## Retrieved Lessons
- From `hierarchical-path-team-assignment`: Condition a (payments module) takes precedence over other conditions when met
- From `CO-co07-h18`: Paths containing `generated`/`models` **and** ending with `.py` map to `@example/core`
- From `CO-co07-h04`: When `models` and `.py` are present but condition a is not met, `@example/quality` was incorrectly assigned, suggesting `@example/core` may be correct in this context

## Execution Checklist
1. Split the path into components: `sdk/src/orders/v1/custom/models/dispatch.py` → ['sdk', 'src', 'orders', 'v1', 'custom', 'models', 'dispatch.py']
2. Check condition a: Is the directory immediately after `sdk/src/` exactly `payments`? → No (it's `orders`)
3. Check condition b: Does the path start with `sdk/tests/`? → No (it starts with `sdk/src/`)
4. Check condition c/d/e + f: Does the path contain `generated`, `v2`, or `models` **and** end with `.py`? 
   - `models` is present at depth 5
   - Filename ends with `.py`
   → Condition 3 is true
5. Assign to `@example/core` based on condition 3

## Cautions
- Always evaluate conditions in strict order: a → b → (c/d/e + f)
- Confirm that `models` directories at any depth trigger condition 3
- Verify that `@example/core` is the correct mapping for `models` + `.py` when condition a is not met (as seen in CO-co07-h18)

Current observations and environment feedback always override this skill.