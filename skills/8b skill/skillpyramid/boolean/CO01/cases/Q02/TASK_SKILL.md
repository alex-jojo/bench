# File Path Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for file paths by prioritizing payments module paths, then generated directories, and finally test files.

## Possible Strategies
1. Check if the path matches the payments module pattern (sdk/src/payments/ or sdk/tests/payments/)
2. If not, check for generated, v2, or models directories at any depth
3. If found, assign to @example/sdk-tooling
4. If not generated, check if path starts with sdk/tests/
5. If found, assign to @example/quality
6. If none match, default to @example/core

## Retrieved Lessons
- Generated directories (c) override test directories (b) per co-co01-h04
- Payments module paths (a) take precedence over all other conditions per co-co01-h13
- Models directories (e) default to core team per co-co01-h15
- .py files default to core team unless other conditions apply

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/ (condition a)
- If not, check for generated/v2/models directories (conditions c/d/e)
- If found, select @example/sdk-tooling
- If not generated, check if path starts with sdk/tests/ (condition b)
- If found, select @example/quality
- If none match, default to @example/core

## Cautions
- Payments module paths override all other conditions
- Generated directories take priority over test directories
- Models directories default to core team
- .py files default to core team unless other conditions apply
- Ensure conditions are evaluated in strict priority order

Current observations and environment feedback always override this skill.