# determine-file-team-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Analyze the file path components to match against predefined conditions. Check for condition a (payments directory) first, then condition b (sdk/tests/ prefix), followed by condition c (generated directory). If none apply, use the default team.

## Retrieved Lessons
- CO-co12-h20: Delegates team determination to shared logic for paths in `sdk/tests/`.
- CO-co12-h07: Uses payments directory to determine team ownership.
- CO-co12-h17: Handles test files with generated components.

## Execution Checklist
1. Split the path into components: `sdk`, `tests`, `payments`, `v1`, `generated`, `codecs`, `refund_codec.test.ts`.
2. Check if the directory immediately after `sdk/tests/` is `payments` (condition a). Yes, `payments` is the next directory.
3. Since condition a is met, assign the team as `@example/payments`. No further checks are needed.

## Cautions
- Conditions are evaluated in strict order. Prioritize condition a over others.
- Verify that directory components are checked at any depth, not just immediate parents.
- The presence of `generated` in the path does not override condition a if it is already satisfied.