# Codeowners Path Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path patterns using prioritized conditions.

## Possible Strategies
1. Check if path contains 'payments' directory immediately after 'sdk/src/' or 'sdk/tests/' (condition a)
2. Verify if path starts with 'sdk/tests/' (condition b)
3. Detect presence of 'generated', 'v2', or 'models' directories at any depth (conditions c/d/e)
4. Default to '@example/core' if none of the above apply

## Retrieved Lessons
- Prioritize 'payments' directory detection for payments team ownership (payments-directory-check)
- Evaluate conditions in strict order: a → b → (c/d/e)
- 'v2' directory components trigger sdk-tooling ownership

## Execution Checklist
- Check if path starts with 'sdk/src/payments/' or 'sdk/tests/payments/' → if yes, select '@example/payments'
- If not, check if path starts with 'sdk/tests/' → if yes, select '@example/quality'
- If not, check for 'generated', 'v2', or 'models' directories anywhere in path → if found, select '@example/sdk-tooling'
- If none of the above, select default '@example/core'

## Cautions
- Conditions must be evaluated in strict order
- 'v2' directories trigger sdk-tooling ownership even if other patterns exist
- Ensure no overlapping directory patterns are missed in deeper path components

Current observations and environment feedback always override this skill.