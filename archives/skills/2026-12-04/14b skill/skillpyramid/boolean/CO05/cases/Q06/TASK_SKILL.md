# Hierarchical Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine team ownership for SDK files using a strict hierarchical evaluation of directory structure and file type conditions.

## Possible Strategies
Evaluate path components in strict hierarchy: payments module > test suite > generated/v2/models directories > core fallback. Use exact directory matches and file type checks.

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Strict hierarchy for payments > test suite > generated/v2/models > core
- **sdk-path-team-mapping**: Abstract pattern for determining team ownership based on path conditions
- **path-to-team-mapping**: Ordered evaluation of path conditions for team assignment
- **CO-co05-h16**: Generated/v2/models in test suite paths map to quality, but only if combined with specific file types
- **CO-co05-h07**: Presence of v2 or generated directories overrides payments module assignment
- **CO-co05-h05**: Generated/v2 directories take precedence over payments/test suite conditions

## Execution Checklist
1. **Check for payments module**:
   - If path starts with `sdk/src/payments/` or `sdk/tests/payments/` → `@example/payments`

2. **Check for test suite**:
   - If path starts with `sdk/tests/` but not under `payments` → `@example/quality`

3. **Check for generated/v2/models directories**:
   - If any directory component is `generated`, `v2`, or `models` at any depth:
     - If filename ends with `.py` → `@example/sdk-tooling`
     - Otherwise → `@example/core`

4. **Default fallback**:
   - If none of the above apply → `@example/core`

## Cautions
- Strict condition precedence: payments > test suite > generated/v2/models > core
- Generated/v2/models directories override test suite ownership
- .py files with generated/models directories map to sdk-tooling
- Core is fallback only when no other conditions apply
- Directory checks must consider any depth, not just immediate parent
- Ensure condition evaluation order is strictly followed

Current observations and environment feedback always override this skill.