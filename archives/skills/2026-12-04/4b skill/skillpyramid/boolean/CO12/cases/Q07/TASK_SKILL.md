# Code Owner Determination by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path components using the repository's CODEOWNERS policy.

## Possible Strategies
Analyze the file path for matching conditions (a, b, c/d/e) in order. Use the first matching condition to assign the team. If none match, use the default.

## Retrieved Lessons
- **downward-atomic-extraction-shared-part**: Evaluates directory components in order (a, b, c, d, e) to determine team ownership.
- **CO-co12-h02**: Delegates team determination to shared logic for directory component analysis.
- **CO-co12-h03**: Uses shared logic to evaluate path components for team assignment.

## Execution Checklist
1. Split the path into components: `sdk/src/payments/v2/generated/models/refund.ts`.
2. Check if the directory immediately after `sdk/src/` is `payments` (condition a). 
   - The path starts with `sdk/src/payments/`, so condition a is satisfied.
3. Determine the team based on condition a: `@example/payments`.
4. No further conditions (b, c, d, e) are evaluated since a is already met.

## Cautions
- Conditions are evaluated in strict order. 
- The default team (`@example/core`) is only used if none of the conditions are met.
- Ensure the path is analyzed correctly relative to `sdk/src/` or `sdk/tests/` directories.