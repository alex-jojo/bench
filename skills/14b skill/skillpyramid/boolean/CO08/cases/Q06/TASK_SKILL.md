# Path-to-Team-Mapping-Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map file paths to the correct team using a prioritized set of conditions: `payments` module, `tests` prefix, and presence of `generated`, `v2`, or `models` directories. Default to `@example/sdk-tooling` if no conditions apply.

## Possible Strategies
Evaluate path components against ordered conditions (a, b, c/d/e) to select the appropriate team, defaulting to core if no conditions match.

## Retrieved Lessons
- **path-to-team-mapping-rules**: Provides foundation for hierarchical condition evaluation and fallback logic. Conditions are evaluated in strict order: a → b → (c/d/e). Presence of `generated`, `v2`, or `models` at any depth overrides condition b.

## Execution Checklist
1. **Split path into components**: `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` → components: `["sdk", "src", "orders", "v2", "custom", "codecs", "dispatch_codec.py"]`
2. **Check condition a**: Is the directory immediately after `sdk/src/` exactly `payments`?  
   - `sdk/src/` is followed by `orders` → ❌ No.
3. **Check condition b**: Does the path start with `sdk/tests/`?  
   - Path starts with `sdk/src/` → ❌ No.
4. **Check condition c/d/e**: Does the path contain `generated`, `v2`, or `models` at any depth?  
   - Contains `v2` → ✅ Yes. Assign to `@example/core`.

## Cautions
- Condition a takes precedence over condition b.
- Presence of `generated`, `v2`, or `models` overrides condition b.
- File extensions (e.g., `.py`) do not affect team assignment unless explicitly stated in conditions.
- Avoid assuming `@example/core` applies to `sdk/tests/` paths unless `generated`, `v2`, or `models` are present.

Current observations and environment feedback always override this skill.