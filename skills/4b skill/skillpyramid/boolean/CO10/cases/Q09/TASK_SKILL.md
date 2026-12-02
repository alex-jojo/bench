# Team Determination for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct CODEOWNERS team for a file path by evaluating prioritized conditions related to directory structure and filename extensions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (condition a). If true, assign `@example/payments`.
2. If condition a fails, check if the path starts with `sdk/tests/` (condition b). If true, assign `@example/sdk-tooling`.
3. If conditions a and b fail, evaluate deeper directories for `generated` (c), `v2` (d), or `models` (e). If any apply, assign team based on context.
4. If none of the above apply, default to `@example/core` if the filename ends with `.py` (condition f).

## Retrieved Lessons
- **payments-directory-check**: Confirms `@example/payments` for paths starting with `sdk/src/payments/`.
- **CO-co10-h01**: Prioritizes `sdk/src/payments/` over other conditions.
- **CO-co10-h12**: Ensures directory-based team assignment follows strict condition order.

## Execution Checklist
- [Check] Does the path start with `sdk/src/payments/`?  
  - If yes: Assign `@example/payments`.  
- [Check] Else, does the path start with `sdk/tests/`?  
  - If yes: Assign `@example/sdk-tooling`.  
- [Check] Else, does the path contain `generated`, `v2`, or `models` in any directory?  
  - If yes: Assign team based on context (e.g., `generated` → `@example/core`, `v2` → `@example/sdk-tooling`).  
- [Check] Else, does the filename end with `.py`?  
  - If yes: Assign `@example/core`.  
- [Default] If none of the above apply: Assign `@example/core`.

## Cautions
- Conditions are evaluated in strict order. Filename checks (f) only apply if earlier conditions fail.
- `generated`, `v2`, and `models` directories may appear at any depth, not just immediately below `payments`.
- `sdk/tests/` paths override `sdk/src/payments/` if both are present.
- File extensions (e.g., `.py`) do not influence team determination unless all higher-priority conditions fail.