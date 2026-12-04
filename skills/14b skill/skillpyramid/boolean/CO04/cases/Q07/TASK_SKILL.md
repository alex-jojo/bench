# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine code ownership for files in a repository based on path patterns and CODEOWNERS policy rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e+f) to determine team ownership, defaulting to core if no conditions match.

## Retrieved Lessons
- **payments-path-rule**: Assigns @example/payments for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`
- **CO-co04-h17**: Maps files with `.py` extension in directories containing `generated`, `v2`, or `models` to @example/sdk-tooling
- **CO-co04-h19**: Confirms `sdk/tests/` paths map to @example/sdk-tooling

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → Assign @example/payments
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes → Assign @example/sdk-tooling
3. **Check conditions c/d/e + f**:
   - Does the path contain `generated`, `v2`, or `models` at any depth AND does the filename end with `.py`?
   - If yes → Assign @example/sdk-tooling
4. **Default**: If none of the above apply → Assign @example/core

## Cautions
- Must strictly follow condition evaluation order (a → b → c/d/e+f)
- Directory checks must account for components at any depth
- The `.py` extension requirement applies only to condition 3
- Avoid assuming mappings not explicitly stated in the task rules

Current observations and environment feedback always override this skill.