# SDK File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership for SDK paths using predefined directory and filename patterns.

## Possible Strategies
1. Parse the file path into components
2. Check conditions in priority order:
   - Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (assigns to @example/payments)
   - Check if the path starts with `sdk/tests/` (assigns to @example/quality)
   - Check if the path contains `generated`, `v2`, or `models` directories (assigns to @example/sdk-tooling)
   - Default to @example/quality if none of the above apply

## Retrieved Lessons
- Use directory structure and filename patterns to determine ownership
- Conditions must be evaluated in strict order: payments directory > tests prefix > tooling directories > default
- Filename extensions do not influence ownership

## Execution Checklist
- Check if path starts with `sdk/src/payments/` or `sdk/tests/payments/` → if yes, select @example/payments
- If not, check if path starts with `sdk/tests/` → if yes, select @example/quality
- If not, check if path contains `generated`, `v2`, or `models` directories → if yes, select @example/sdk-tooling
- If none of the above, select @example/quality as default

## Cautions
- Conditions must be evaluated in strict priority order
- The default option (@example/quality) is used only when no other conditions are met
- Ensure nested directories are evaluated for all conditions

Current observations and environment feedback always override this skill.