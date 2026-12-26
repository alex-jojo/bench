# File Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path in the `sdk` directory using a strict hierarchical evaluation of directory structure and file type conditions.

## Possible Strategies
Evaluate conditions in strict priority order: 
1. Check for `payments` module (a)
2. Check for test suite (b)
3. Check for generated/v2/models directories and .py extension (c/d/e + f)
4. Default to core

## Retrieved Lessons
- **hierarchical-path-team-mapping**: Payments > test suite > generated/v2/models > core hierarchy
- **sdk-path-team-mapping**: Abstract pattern for path-based team assignment
- **path-to-team-mapping**: Ordered evaluation of path conditions
- **CO-co05-h16**: Test suite paths with generated/v2/models directories may map to quality or sdk-tooling depending on file extension
- **CO-co05-h05**: Presence of v2 or generated directories overrides payments module assignment
- **CO-co05-h07**: v2 directory with .py files maps to sdk-tooling even if nested under payments

## Execution Checklist
1. **Check for payments module**: 
   - If directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`

2. **Check for test suite**: 
   - If path starts with `sdk/tests/` but not under `payments`, consider `@example/quality`

3. **Check for generated/v2/models directories**: 
   - If any directory component is `generated`, `v2`, or `models` at any depth:
     - If filename ends with `.py`, assign to `@example/sdk-tooling`
     - Otherwise, assign to `@example/quality`

4. **Default fallback**: 
   - If none of the above apply, assign to `@example/core`

## Cautions
- Strict precedence: payments > test suite > generated/v2/models > core
- Generated/v2/models directories override test suite ownership
- .py files with generated/models directories map to sdk-tooling
- Core is fallback only when no other conditions apply
- Ensure evaluation follows strict priority order
- Verify filename extensions accurately
- Handle nested directory structures correctly

Current observations and environment feedback always override this skill.