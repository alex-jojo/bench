# Path-to-Team Mapping Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into one of four teams based on hierarchical path evaluation and prioritized conditions.

## Possible Strategies
Evaluate conditions in strict priority order:
1. Check if the file is in the payments module (condition a)
2. Check if the file is in test directories (condition b)
3. Check for generated code patterns (conditions c/d/e) or Python files (condition f)

## Retrieved Lessons
- **path-to-team-mapping-logic** provides the core hierarchical evaluation framework with strict condition prioritization
- **CO-co02-h17** clarifies that `v2/models/generated` patterns with `.py` files may conflict with payments module ownership but are overridden by condition a
- **CO-co02-h03** establishes that `sdk/tests/` paths with `generated` directories map to payments, not quality
- **CO-co02-h09** confirms that condition a (payments module) and condition f (`.py` files) override all other patterns

## Execution Checklist
1. **Check Condition a**:
   - Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?
   - If yes → assign `@example/payments` immediately

2. **Check Condition b** (if a is false):
   - Does the path start with `sdk/tests/`?
   - If yes → assign `@example/quality`

3. **Check Condition c/d/e/f** (if a and b are false):
   - Does any directory component match `generated`, `v2`, or `models` (at any depth)?
   - OR does the filename end with `.py`?
   - If yes → assign `@example/sdk-tooling`

4. **Default** (if none of the above conditions apply):
   - Assign `@example/core`

## Cautions
- Strictly follow evaluation order: a > b > c/d/e/f
- Condition a overrides all other patterns even if deeper directories contain `generated`, `v2`, or `models`
- The default `@example/core` only applies when no conditions match
- Python files (`.py`) only affect classification when condition a and b are false

Current observations and environment feedback always override this skill.