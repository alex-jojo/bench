# Hierarchical Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for SDK files using a strict hierarchical evaluation of directory structure and file type conditions.

## Possible Strategies
Evaluate path conditions in strict hierarchy: **a (payments module)** → **b (test suite)** → **c/d/e (generated/v2/models)** → **default (core)**. Override test suite ownership if generated/v2/models directories are present and filename ends with `.py`.

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Strict hierarchy evaluation (payments > test suite > generated/v2/models > core)
- **sdk-path-team-mapping**: Abstract pattern for team ownership based on path conditions
- **CO-co05-h16**: File ownership assignment with generated/models focus
- **CO-co05-h05**: Generated/v2 directories override test suite ownership
- **CO-co05-h07**: Presence of `v2` in path overrides `payments` module

## Execution Checklist
1. **Check for payments module (a)**: 
   - If path starts with `sdk/src/` or `sdk/tests/` and next directory is `payments`, assign to `@example/payments`.

2. **Check for test suite (b)**: 
   - If path starts with `sdk/tests/` but not under `payments`, proceed to next check.

3. **Check for generated/v2/models (c/d/e)**: 
   - If any directory component is `generated`, `v2`, or `models` at any depth, check filename extension:
     - If filename ends with `.py`, assign to `@example/sdk-tooling`.
     - Otherwise, assign to `@example/core`.

4. **Default to core**: 
   - If none of the above apply, assign to `@example/core`.

## Cautions
- Ensure conditions are evaluated in strict order: a > b > c/d/e > core.
- Avoid conflating directory depth with condition priority.
- Verify filename extensions match expected patterns (`.py` for sdk-tooling).
- Generated/v2/models directories override test suite ownership if they appear in the path.
- Test suite paths without generated/v2/models may map to `@example/quality` if no higher-priority conditions apply.

Current observations and environment feedback always override this skill.