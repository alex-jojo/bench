# determine-file-owner-by-path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path based on directory structure and filename rules.

## Possible Strategies
1. Check if the path meets any of the defined conditions (a, b, c, d, e) in order.
2. If none of the conditions are met, apply the default rule (f).
3. Use the prioritized conditions to evaluate the path structure and filename suffix.

## Retrieved Lessons
- CO-co06-h02: Uses directory structure and filename rules to determine team assignment.
- CO-co06-h11: Assigns test files to the quality team based on directory and filename rules.
- CO-co06-h20: Handles 'models' directory components by defaulting to core team.

## Execution Checklist
- Split the path into components and check for 'payments', 'tests', 'generated', 'v2', or 'models' directories.
- Check if the path starts with 'sdk/tests/'.
- Verify if any directory component is 'generated', 'v2', or 'models'.
- Confirm the filename ends with '.py'.
- If none of the above conditions are met, default to '@example/core'.

## Cautions
- Ensure path analysis strictly follows the condition order (a → b → c → d → e → f).
- Default assignment applies only when no conditions are met.
- Verify that 'models' directories are not confused with filenames.
- Current environment feedback always overrides the skill's output.