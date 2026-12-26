# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path based on the CODEOWNERS policy using structured condition evaluation.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to determine team ownership, prioritizing test directories and generated code patterns.

## Retrieved Lessons
- **CO-co09-h02**: Focus on codec/test file patterns in SDK directories
- **CO-co09-h06**: Recognize v2 and test directories as quality team indicators
- **CO-co09-h09**: Associate custom/test_dispatch_codec.py with quality team
- **CO-co09-h12**: Prioritize `b AND (d OR e OR c) AND f` for `@example/sdk-tooling`

## Execution Checklist
1. **Parse path components**: Split the file path on `/` and identify directory components and filename
2. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - If yes → Assign `@example/core`
3. **Check condition b**: Does the path start with `sdk/tests/`?
   - If yes → Proceed to check for `generated`, `v2`, or `models` directories
4. **Check condition c/d/e**: Does the path contain any directory component of `generated`, `v2`, or `models` at any depth?
   - If yes → Assign `@example/sdk-tooling` (if filename ends with `.py`)
   - If no → Default to `@example/quality`
5. **Default case**: If none of the above conditions apply → Assign `@example/core`

## Cautions
- Avoid assuming team ownership based on filename content alone
- Verify condition evaluation order strictly
- Default to `@example/core` only when no conditions match
- The presence of `.py` files may influence team assignment but is not a direct decision condition

Current observations and environment feedback always override this skill.