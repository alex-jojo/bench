# Codeowners Path Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using specific conditions and defaults.

## Possible Strategies
Analyze the file path against conditions a, b, c, d, e, f in order. If none match, use the default team.

## Retrieved Lessons
- **CO-co08-h08**: Check for `generated` (condition c) or `v2` (condition d) if higher-priority conditions (a, b) are false.
- **CO-co08-h05**: `generated` directories map to `@example/sdk-tooling`, while `v2` directories map to `@example/core`.
- **CO-co08-h01**: `v2` directories map to `@example/core` if no higher-priority conditions are met.

## Execution Checklist
1. **Check condition a**: Is the directory immediately after `sdk/src/` or `sdk/tests/` exactly `payments`?
   - Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts` → No (`orders` ≠ `payments`).
2. **Check condition b**: Does the path start with `sdk/tests/`?
   - Path: `sdk/src/...` → No.
3. **Check condition c**: Does the path contain a directory component `generated`?
   - Path: `sdk/src/...` → No.
4. **Check condition d**: Does the path contain a directory component `v2`?
   - Path: `v1` → No.
5. **Check condition e**: Does the path contain a directory component `models`?
   - Path: `codecs` → No.
6. **Check condition f**: Does the filename end with `.py`?
   - Filename: `dispatch_codec.ts` → No.
7. **Default**: Use the default team (`@example/core`) if none of the conditions are met.

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).
- The default team is `@example/core` if no conditions are met.
- Ensure conditions are evaluated in order. Default selection requires no matching conditions.
Current observations and environment feedback always override this skill.