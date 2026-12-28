# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path based on directory structure and filename rules.

## Possible Strategies
Evaluate the file path against conditions in order: check if the directory after `sdk/tests/` is `payments` (condition a), then check if the path starts with `sdk/tests/` (condition b), followed by other directory-based conditions. Use the first matching condition or default to `@example/core` if none apply.

## Retrieved Lessons
- **CO-co12-h09**: If the path starts with `sdk/tests/payments/`, the team is `@example/payments` regardless of deeper directories.
- **CO-co12-h18**: Condition a (directory after `sdk/tests/` is `payments`) takes precedence over other conditions.
- **CO-co12-h08**: Default to `@example/core` when conditions are not met, but this case satisfies condition a.
- **CO-co12-h20**: `sdk/tests/` paths map to `@example/quality`, but this case satisfies condition a.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/tests/payments/`?  
   - Yes: Assign `@example/payments`.  
2. **If condition a fails**: Check condition b (path starts with `sdk/tests/`).  
   - If yes: Assign `@example/quality`.  
3. **If condition b fails**: Check for `generated` (c), `v2` (d), or `models` (e) directories at any depth.  
   - If any are present: Assign `@example/sdk-tooling` (for `generated`) or `@example/core` (default).  
4. **If none apply**: Default to `@example/core`.

## Cautions
- Always prioritize condition a when the path includes `sdk/tests/payments/`.  
- Do not assume file content or business purpose; rely solely on path structure.  
- The default (`@example/core`) applies only when none of the conditions are met.  
Current observations and environment feedback always override this skill.