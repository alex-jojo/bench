# Code Owners Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy conditions.

## Possible Strategies
Evaluate the file path against conditions a-f in order. Conditions c, d, e, and f are checked for directory or filename patterns. The first matching condition determines the team, with a default fallback.

## Retrieved Lessons
- **Condition e (models directory)** maps to `@example/payments` when present in the path (e.g., `sdk/src/orders/v1/custom/models/...`).
- **Condition b (sdk/tests)** takes precedence over other conditions if true.
- **Condition c (generated directory)** can override other conditions but is only relevant if present.
- **Condition d (v2 directory)** is checked after c but before e.
- **Condition f (filename ends with .py)** is the fallback if no other conditions apply.

## Execution Checklist
1. Split the path into components: `sdk/src/orders/v1/custom/models/dispatch.py`
2. Check if the directory immediately after `sdk/src/` is `payments` → **false** (it's `orders`)
3. Check if the path starts with `sdk/tests/` → **false** (it's `sdk/src/`)
4. Check for a directory component `generated` → **false** (no `generated` in path)
5. Check for a directory component `v2` → **false** (it's `v1`)
6. Check for a directory component `models` → **true** (path includes `models/`)
7. Check if filename ends with `.py` → **true** (filename is `dispatch.py`)

## Cautions
- Conditions are evaluated in strict order (a → b → c → d → e → f).
- If `models/` is present, it overrides other conditions (e.g., `generated/` or `v2/`).
- The default fallback is `@example/core` if no conditions apply.
- Verify directory depth and exact matches for conditions.