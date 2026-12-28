# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for files based on path structure using predefined conditions.

## Possible Strategies
1. Split the file path into components
2. Check conditions in order of priority (a > b > c > d > e > f)
3. Apply the first matching condition
4. Use default if no conditions are met

## Retrieved Lessons
- Condition b (path starts with sdk/tests/) directly maps to @example/quality
- Generated directories (condition c) and models directories (condition e) take precedence only if higher conditions fail
- Filename extensions (condition f) are secondary to directory structure

## Execution Checklist
- Split path into components: ["sdk", "tests", "orders", "v1", "generated", "models", "test_dispatch.py"]
- Check condition a: "payments" directory immediately after sdk/src/ or sdk/tests/ → false
- Check condition b: path starts with "sdk/tests/" → true (use @example/quality)
- No higher priority conditions are met

## Cautions
- Conditions must be evaluated in strict order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" can occur at any depth
- Filename extensions are secondary to directory structure
- Current observations and environment feedback always override this skill