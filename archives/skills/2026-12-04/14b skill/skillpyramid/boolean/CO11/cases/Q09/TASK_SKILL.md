# Path-to-Team Mapping for CODEOWNERS Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team ownership for a file path using a strict priority hierarchy based on directory structure and filename patterns.

## Possible Strategies
Evaluate path conditions in strict priority order: 
1. Check if the directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a).
2. Check if the path starts with `sdk/tests/` (condition b).
3. Check for presence of `generated`, `v2`, or `models` directories at any depth (conditions c/d/e).
4. If none match, use the default team.

## Retrieved Lessons
- **CO-co11-h19**: For paths in `sdk/src/` that are not under `payments`, use shared priority-based logic. If the result is `@example/quality`, further investigation is required.
- **CO-co11-h11**: Paths with `models` in `sdk/tests/` and `.py` files map to `@example/sdk-tooling`, but this does not apply to `sdk/src/` paths.
- **priority-based-path-to-team-mapping**: Higher-priority conditions (a > b > c/d/e) override lower ones. Paths with `generated`, `v2`, or `models` but not meeting higher conditions map to `@example/core` unless in `sdk/tests/` with `.py`.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?  
   - If yes → Assign `@example/payments` and stop.
   - If no → Proceed.
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If yes → Check if any directory component is `generated`, `v2`, or `models` **and** filename ends with `.py`.  
     - If yes → Assign `@example/sdk-tooling` and stop.  
     - If no → Proceed.
   - If no → Proceed.
3. **Check conditions c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
   - If yes → Assign `@example/core` and stop.  
   - If no → Proceed.
4. **Default**: Assign `@example/quality`.

## Cautions
- Ambiguity may arise if conditions c/d/e are true but no explicit rules map them to a team. In such cases, use the default unless overridden by higher conditions.
- Do not assume `.py` files in `sdk/src/` map to `@example/sdk-tooling` unless condition b is true.
- Avoid using `@example/core` as a default for paths outside `sdk/` or without `generated`, `v2`, or `models`.

Current observations and environment feedback always override this skill.