# Determine File Owner by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
Evaluate the file path against the conditions in order: 
1. Check if the path starts with `sdk/tests/` (condition b). 
2. If not, check if the directory after `sdk/src/` or `sdk/tests/` is `payments` (condition a). 
3. If not, check for directories `generated` (c), `v2` (d), or `models` (e). 
4. If none apply, use the default `@example/core`.

## Retrieved Lessons
- **Condition b (path starts with `sdk/tests/`)** always overrides other conditions and maps to `@example/quality`. 
- **Condition a** (directory after `sdk/tests/` is `payments`) maps to `@example/payments` but is overridden by condition b. 
- **Condition d** (directory `v2`) and **condition e** (directory `models`) are only relevant if conditions a-b fail. 

## Execution Checklist
1. **Check if the path starts with `sdk/tests/`**: 
   - For `sdk/tests/orders/v2/custom/codecs/test_dispatch_codec.py`, this is true. 
   - **Team**: `@example/quality` (condition b). 
2. **No further conditions apply**: 
   - Condition a (payments directory) is false. 
   - Conditions c (generated), d (v2), and e (models) are not triggered. 
3. **Default**: Not used since condition b is true. 

## Cautions
- **Condition order matters**: Always evaluate conditions in the specified sequence. 
- **Condition b takes precedence**: Even if `payments` or `v2` directories are present, `sdk/tests/` paths always map to `@example/quality`. 
- **Default usage**: Only apply if none of the conditions are met (e.g., `sdk/src/nonpayments/...`). 

Current observations and environment feedback always override this skill.