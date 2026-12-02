# Team Determination for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path by evaluating the path against the repository's CODEOWNERS policy conditions.

## Possible Strategies
1. Check if the path starts with `sdk/src/payments/` (condition a) → team `@example/payments`.
2. If not, check if the path starts with `sdk/tests/` (condition b) → team `@example/sdk-tooling`.
3. If not, check for any directory component that is `generated` (condition c), `v2` (condition d), or `models` (condition e) → team based on the first matching condition.
4. If none of the above conditions are met, default to `@example/core`.

## Retrieved Lessons
- **CO-co10-h09**: Prioritizes `sdk/src/payments/` over `sdk/tests/` and checks for `v2` as a directory component.
- **CO-co10-h10**: Maps `sdk/tests/` paths to `@example/quality` but allows overrides for higher-priority conditions.
- **CO-co10-h01**: Uses `payments-directory-check` for paths starting with `sdk/src/payments/`.

## Execution Checklist
1. **Check condition a**: Does the path start with `sdk/src/payments/`?  
   - Path: `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` → **No**.
2. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Path: `sdk/src/...` → **No**.
3. **Check condition d**: Does the path contain a directory component `v2`?  
   - Path: `sdk/src/orders/v2/...` → **Yes**.
4. **Apply condition d**: Team is determined based on the presence of `v2` as a directory component.  
   - **Team: @example/core** (default, as no specific team is defined for `v2`).

## Cautions
- Ensure conditions are evaluated in order: a → b → c → d → e.
- If `v2` is present but no specific team is defined, default to `@example/core`.
- File extensions (e.g., `.ts`, `.py`) do not influence team determination.
- Always verify the path structure against the repository's policy.