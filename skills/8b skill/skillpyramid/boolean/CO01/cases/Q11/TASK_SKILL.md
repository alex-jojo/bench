# File Path Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies the correct team for file paths by prioritizing payments module paths, then generated directories, and finally test files.

## Possible Strategies
1. Check if the path matches the payments module pattern (sdk/src/payments/ or sdk/tests/payments/)
2. If not, check for generated directories (any occurrence of "generated" in the path)
3. If not, check if the path starts with sdk/tests/
4. If none match, default to the core team

## Retrieved Lessons
- Payments module paths (condition a) take precedence over all other conditions
- Generated directories (c) override test directories (b)
- Test files (b/f) are the lowest priority
- Default behavior is @example/core unless overridden

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ → @example/payments
- If not, check for any occurrence of "generated" in the path → @example/sdk-tooling
- If not, check if path starts with sdk/tests/ → @example/quality
- If none match, default to @example/core

## Cautions
- Payments module paths override all other conditions
- Generated directories take precedence over test directories
- Ensure paths with multiple matching conditions are handled correctly
- Default behavior is only used when no other conditions are met

Current observations and environment feedback always override this skill.