# Path-to-Team Mapping Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team label for a file path by evaluating directory patterns and filename extensions in a prioritized order.

## Possible Strategies
Evaluate path components against prioritized conditions (a, b, and c/d/e) to determine team ownership, using directory structure and filename patterns.

## Retrieved Lessons
- **hierarchical-path-to-team-mapping**: Prioritized evaluation of directory patterns where earlier conditions override later ones.
- **path-to-team-mapping-evaluation**: Hierarchical evaluation of file paths for team ownership, emphasizing strict condition order.
- **CO-co02-h08**: File paths starting with `sdk/tests/` map to `@example/quality` unless overridden by condition a (e.g., `sdk/tests/payments/`).
- **CO-co02-h10**: Paths starting with `sdk/tests/` are assigned to `@example/quality`, but condition a (e.g., `sdk/tests/payments/`) takes precedence.
- **CO-co02-h04**: Paths with `generated` and `v2` are not `@example/payments` unless condition a is satisfied.
- **CO-co02-h13**: Paths under `sdk/src/payments/` or `sdk/tests/payments/` map directly to `@example/payments`.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - If **yes**, assign `@example/payments` (takes precedence over all other conditions).
   - If **no**, proceed to condition b.

2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If **yes**, assign `@example/quality` (unless overridden by condition a).
   - If **no**, proceed to condition c/d/e.

3. **Check for generated/v2/models directories**: Is there any directory component (at any depth) named `generated`, `v2`, or `models`?  
   - If **yes**, assign `@example/sdk-tooling`.
   - If **no**, proceed to default.

4. **Default fallback**: If none of the above apply, assign `@example/core`.

## Cautions
- **Condition a overrides all others**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, no further checks are needed.
- **Generated/v2/models only apply if higher conditions fail**: These directories are evaluated only if conditions a and b are false.
- **Filename extensions are irrelevant unless condition a/b/c/d/e fail**: For example, `.test.ts` files are not directly relevant unless no other conditions apply.
- **Avoid assuming condition b applies to all `sdk/tests/` paths**: Only if condition a is false.

Current observations and environment feedback always override this skill.