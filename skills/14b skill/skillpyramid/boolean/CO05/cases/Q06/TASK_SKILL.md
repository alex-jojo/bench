# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into one of four teams based on hierarchical path evaluation rules for `sdk` directories, `models` subdirectories, and `.py` file extensions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (highest priority)
2. Check if the path starts with `sdk/tests/` (test-specific team)
3. Check for presence of `generated`, `v2`, or `models` directories at any depth AND a `.py` file extension
4. Default to core team if none of the above apply

## Retrieved Lessons
- **CO-co05-h18**: Prioritize payments directories over generated/models directories
- **CO-co05-h04**: Payments directory paths override other conditions
- **CO-co05-h08**: Dispatch.py files in models directories map to sdk-tooling

## Execution Checklist
1. **Check payments directory**: If path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`
2. **Check test paths**: If path starts with `sdk/tests/`, assign `@example/quality`
3. **Check models/generated/v2 with .py**: 
   - If any directory component is `generated`, `v2`, or `models` at any depth
   - AND filename ends with `.py`
   - Assign `@example/sdk-tooling`
4. **Default assignment**: If none of the above, assign `@example/core`

## Cautions
- Never assume team mappings not explicitly defined in the rules
- Verify that `models`/`v2`/`generated` checks consider all directory depths
- Confirm `.py` extension is required for condition 3
- Payments directories override all other conditions

Current observations and environment feedback always override this skill.