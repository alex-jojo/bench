# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files in a code repository based on hierarchical path conditions with precedence rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e, f) to determine team ownership, prioritizing immediate directory structure over nested components.

## Retrieved Lessons
- **payments-module-generated-models-to-quality**: Excludes `.py` files from quality assignment
- **hierarchical-path-team-assignment**: Uses precedence rules for directory evaluation
- **CO-co08-h10**: Focuses on refund.py files in generated/models/v2

## Execution Checklist
1. Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
   - If true, assign to `@example/payments`
2. If not, check if path starts with `sdk/tests/` (condition b)
   - If true, evaluate nested conditions:
     - If path contains `generated`, `models`, or `v2` directories → `@example/quality` or `@example/sdk-tooling` (depending on file type)
     - `.py` files in `generated`/`models` → `@example/sdk-tooling`
3. If not, check for `generated`, `models`, or `v2` directories at any depth (conditions c/d/e)
   - `.py` files → `@example/sdk-tooling`
   - Non-`.py` files → `@example/core` or `@example/quality` (depending on context)
4. Default to `@example/core` for unclassified cases

## Cautions
- Condition a takes precedence over nested directory checks
- `generated`/`models`/`v2` patterns only apply to non-`.py` files
- Default assignment requires all conditions to fail

Current observations and environment feedback always override this skill.