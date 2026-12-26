# File Path to Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file path based on CODEOWNERS policy using directory structure and file naming rules.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) and map to team based on first-matched rule or default.

## Retrieved Lessons
- **CO-co12-h10**: Recognizes `v2` and `dispatch_codec.py` patterns in paths
- **CO-co12-h12**: Maps test files to `@example/quality` when starting with `sdk/tests/`
- **CO-co12-h13**: Associates `v2` directory with `@example/sdk-tooling`
- **CO-co12-h17**: Prioritizes `models` in test paths for `@example/quality`

## Execution Checklist
1. Split path into components: `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` → `["sdk", "src", "orders", "v2", "custom", "codecs", "dispatch_codec.py"]`
2. Check condition a: Is directory immediately after `sdk/src/` exactly `payments`?  
   - `orders` ≠ `payments` → ❌
3. Check condition b: Does path start with `sdk/tests/`?  
   - Starts with `sdk/src/` → ❌
4. Check condition c/d/e: Does any directory component match `generated`, `v2`, or `models`?  
   - `v2` is present → ✅
5. Apply first-matched rule:  
   - Condition d (`v2`) → Map to `@example/sdk-tooling`

## Cautions
- Must follow strict condition evaluation order (a → b → c/d/e)
- Default team `@example/core` is fallback when no conditions match
- File extensions (`.py`) are critical for condition evaluation
- Conflicting rules about `models` in test paths require explicit validation

Current observations and environment feedback always override this skill.