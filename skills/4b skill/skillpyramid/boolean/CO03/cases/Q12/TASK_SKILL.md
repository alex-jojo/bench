# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team ownership for files in the sdk/src/payments/ directory based on path structure and condition priority.

## Possible Strategies
1. Check if the path satisfies condition a (payments directory after sdk/src/)
2. If not, check condition b (path starts with sdk/tests/)
3. If not, check for any of c/d/e (generated, v2, models) directory components
4. Use payments-module-logic for paths in sdk/src/payments/...

## Retrieved Lessons
- Use payments-module-logic for sdk/src/payments/ paths (CO-co03-h01)
- Prioritize condition a over generated/v2/models (CO-co03-h09)
- Apply standardized payment processing logic for payments directory (payments-module-logic)

## Execution Checklist
- [Check] Path starts with sdk/src/payments/ (satisfies condition a)
- [Verify] No higher-priority condition (b/c/d/e) overrides
- [Apply] Payments team assignment per condition a
- [Confirm] No generated/v2/models override due to condition priority

## Cautions
- Always check directory components at any depth
- Condition a takes precedence over generated/v2/models
- Filename extension (.py) is irrelevant for team assignment
- Default team (@example/core) only if no conditions are met

Current observations and environment feedback always override this skill.