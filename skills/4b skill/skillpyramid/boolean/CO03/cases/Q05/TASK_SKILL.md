# Codeowner Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team owning a file based on its path using the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path starts with `sdk/tests/` (condition **b**).
2. If not, check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition **a**).
3. If not, check for any directory component matching `generated`, `v2`, or `models` (condition **c**).
4. If none match, default to the team based on the file's extension (condition **f**).

## Retrieved Lessons
- **CO-co03-h03**: Path starting with `sdk/tests/` maps to `@example/quality`.
- **CO-co03-h19**: Directory components like `v2` or `generated` override earlier conditions.
- **CO-co03-h02**: `v2` in the path maps to `@example/quality`.
- **CO-co03-h01**: `payments` directory after `sdk/src/` maps to `@example/payments`.

## Execution Checklist
1. **Check if the path starts with `sdk/tests/`**:
   - Path: `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts`
   - **Yes**, the path starts with `sdk/tests/` → **Use condition b**.
2. **If condition b is true**, the team is `@example/quality`.
3. **If condition b is false**, check condition a:
   - Directory after `sdk/tests/` is `payments` → **Yes** → **Use condition a**.
4. **If condition a is false**, check condition c:
   - Any directory component is `generated`, `v2`, or `models` → **No**.
5. **If none apply**, check condition f:
   - Filename ends with `.py` → **No** (filename ends with `.ts`).

## Cautions
- Conditions must be evaluated in strict order: **b → a → c → f**.
- File extensions (f) only apply if no other conditions are met.
- The example path `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` satisfies condition b, overriding condition a.
- If `v2` or `generated` directories are present, they override earlier conditions.
- Always prioritize the first true condition in the order: **b, a, c, f**.