# Path Ownership Evaluation for CODEOWNERS Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into one of four teams (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, `@example/core`) based on path structure and CODEOWNERS rules.

## Possible Strategies
1. Check for `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
2. Check for `sdk/tests/` prefix (condition b)
3. Check for `generated`, `v2`, or `models` directories at any depth (conditions c/d/e)
4. Check if filename ends with `.py` (condition f)
5. Default to `@example/core` if no conditions match

## Retrieved Lessons
- **CO-co06-h01**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` must map to `@example/payments` regardless of deeper components.
- **hierarchical-path-evaluation**: Conditions must be evaluated in strict order (a > b > c/d/e > f).
- **CO-co06-h02**: If `generated`, `v2`, and `.py` are all present, assign to `@example/sdk-tooling`.
- **CO-co06-h12**: Presence of `v2` in path may map to `@example/payments` even without immediate `payments` directory (but this is unconfirmed).
- **CO-co06-h08**: Paths starting with `sdk/tests/` map to `@example/core` unless overridden by higher conditions.

## Execution Checklist
1. Split the path into components: `sdk/src/orders/v1/custom/codecs/dispatch_codec.py`
2. Check condition a: Is the directory immediately after `sdk/src/` exactly `payments`? ❌ No (`orders` instead)
3. Check condition b: Does the path start with `sdk/tests/`? ❌ No (`sdk/src/` instead)
4. Check conditions c/d/e: Are there `generated`, `v2`, or `models` directories at any depth? ❌ No (`v1` and `custom` present, not `v2`)
5. Check condition f: Does the filename end with `.py`? ✅ Yes
6. Assign to `@example/sdk-tooling` based on condition f (no higher conditions matched)

## Cautions
- Do not assume `v1` directories map to any specific team without explicit rules.
- `@example/core` is the default only if no conditions match, but `.py` files with no deeper conditions map to `@example/sdk-tooling`.
- Avoid conflating `v1` with `v2` in path evaluation (they are distinct conditions).
- Ensure `generated`, `v2`, or `models` are checked at any depth, not just immediate parent directories.

Current observations and environment feedback always override this skill.