# Team Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns files to teams based on directory structure with prioritized rules for consistency.

## Possible Strategies
Evaluate the file path against prioritized directory rules: test directories override payments directories, which override generated/v2/models directories, with @example/core as default.

## Retrieved Lessons
- Prioritize test directories (sdk/tests/) over payments directories (sdk/src/payments/ or sdk/tests/payments/)
- Generated/v2/models directories take precedence over core
- Filename extensions (.py) are irrelevant to team assignment

## Execution Checklist
1. Split the path into components: sdk/src/orders/v2/generated/models/dispatch.py
2. Check if path starts with sdk/tests/ (condition b) → false
3. Check if directory after sdk/src/ or sdk/tests/ is payments (condition a) → false
4. Check for generated/v2/models directories (conditions c/d/e) → true (contains v2, generated, models)
5. Assign to @example/sdk-tooling

## Cautions
Conditions are evaluated in strict order. Nested directories are evaluated for conditions at any depth. Filename extensions are irrelevant to team assignment. Current observations and environment feedback always override this skill.