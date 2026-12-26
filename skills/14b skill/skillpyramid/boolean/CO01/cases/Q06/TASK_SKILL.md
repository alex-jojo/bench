# Hierarchical Path Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the repository team ownership for a file path based on a strict hierarchical evaluation of conditions, mapping to one of four predefined labels.

## Possible Strategies
1. **Condition a**: Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (immediate `payments` subdirectory under `sdk/src/` or `sdk/tests/`)
2. **Condition b**: If a fails, check if the path starts with `sdk/tests/`
3. **Condition c/d/e**: If b fails, check for any directory component containing `generated`, `v2`, or `models` at any depth
4. **Condition f**: If c/d/e fails, check if the filename ends with `.py`
5. **Default**: If none apply, use `@example/core`

## Retrieved Lessons
- **hierarchical-path-team-assignment-framework**: Provides structure for condition-based team assignment, emphasizing strict evaluation order and fallback logic.
- **path-based-team-assignment-logic**: Establishes a clear hierarchy for evaluating conditions, ensuring that deeper directory components are checked after initial path prefixes.
- **CO-co01-h10**: Demonstrates that the presence of `generated` (c) alone is insufficient to trigger a team label unless paired with `v2` (d) or `models` (e) and `.py` (f).

## Execution Checklist
1. **Split the path**: Identify the filename (`dispatch_codec.py`) and directory components (`sdk`, `src`, `orders`, `v1`, `custom`, `codecs`).
2. **Check Condition a**: Does the path start with `sdk/src/payments/` or `sdk/tests/payments/`?  
   - `sdk/src/orders/` → **No**.
3. **Check Condition b**: Does the path start with `sdk/tests/`?  
   - `sdk/src/` → **No**.
4. **Check Condition c/d/e**: Are there any directory components `generated`, `v2`, or `models` at any depth?  
   - `v1` is present, but not `v2`. No `generated` or `models`.  
   - **No match**.
5. **Check Condition f**: Does the filename end with `.py`?  
   - Yes, but this only applies if no prior conditions are met.  
   - Since conditions a, b, and c/d/e are false, **proceed to default**.
6. **Apply Default**: Assign `@example/core` when no conditions match.

## Cautions
- **Condition Order is Critical**: Evaluating conditions out of order (e.g., checking `v2` before `payments`) may lead to incorrect team assignments.
- **Generated Directories at Any Depth**: Even nested `generated` directories (e.g., `sdk/src/orders/generated/`) must be explicitly checked.
- **Filename Extensions Alone Are Not Sufficient**: A `.py` extension (`condition f`) only influences the outcome if no higher-priority conditions are met.

Current observations and environment feedback always override this skill.