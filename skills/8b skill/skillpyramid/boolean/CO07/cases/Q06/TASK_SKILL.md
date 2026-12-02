# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the CODEOWNERS team for a file path by evaluating directory structure and filename patterns against predefined rules.

## Possible Strategies
1. **Check condition a**: If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign to `@example/payments`.
2. **Check condition b**: If the path starts with `sdk/tests/`, assign to `@example/quality`.
3. **Check condition c**: If any directory component is `generated`, re-evaluate team mapping (may override other conditions).
4. **Check condition d**: If any directory component is `v2`, assign to `@example/quality` or `@example/payments` (conflicting rules require further validation).
5. **Check condition e**: If any directory component is `models`, consider `@example/core` or `@example/sdk-tooling` (but prioritize higher conditions).
6. **Default**: If none of the above apply, use `@example/core`.

## Retrieved Lessons
- **Condition a** (payments directory) typically maps to `@example/payments`, but exceptions exist (e.g., `models` subdirectories may override this).
- **Condition b** (sdk/tests/) consistently maps to `@example/quality`, even in nested paths like `sdk/tests/payments/`.
- **Condition d** (v2 directory) has conflicting mappings: some cases map to `@example/quality`, others to `@example/payments`. Prioritize `@example/quality` when `v2` appears in `sdk/src/` or `sdk/tests/`.
- **Condition e** (models directory) may suggest `@example/core` or `@example/sdk-tooling`, but these are secondary to higher-priority conditions.
- **Condition c** (generated directory) does not reliably map to `@example/sdk-tooling` and requires re-evaluation in context.

## Execution Checklist
1. **Parse the path**: Split into components and identify the filename.
2. **Check condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - If yes → `@example/payments`.
3. **Check condition b**: Does the path start with `sdk/tests/`?  
   - If yes → `@example/quality`.
4. **Check condition c**: Is `generated` a directory component anywhere in the path?  
   - If yes → Re-evaluate team mapping (consider `@example/core` or `@example/sdk-tooling`).
5. **Check condition d**: Is `v2` a directory component anywhere in the path?  
   - If yes → `@example/quality` (prioritize over `@example/payments` for `sdk/src/` paths).
6. **Check condition e**: Is `models` a directory component?  
   - If yes → Consider `@example/core` or `@example/sdk-tooling` (but defer to higher conditions).
7. **Default**: If none of the above apply → `@example/core`.

## Cautions
- **Condition a** may not always map to `@example/payments` (e.g., paths with `models` subdirectories).
- **Condition d** has conflicting mappings; use `@example/quality` for `sdk/src/` paths and `@example/payments` for `sdk/tests/` paths.
- **Condition c** does not reliably map to `@example/sdk-tooling`; re-evaluate based on context.
- **Condition e** may suggest `@example/core` or `@example/sdk-tooling`, but these are secondary to higher-priority conditions.
- **Default** (`@example/core`) is a fallback; ensure it aligns with repository policies for unclassified paths.

Current observations and environment feedback always override this skill.