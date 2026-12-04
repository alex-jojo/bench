# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the repository's CODEOWNERS policy using a structured evaluation of path conditions.

## Possible Strategies
1. Split the file path into components and evaluate conditions in strict order: a → b → c → d → e → f
2. Check for immediate `payments` directory after `sdk/src/` or `sdk/tests/` (condition a)
3. If condition a fails, check if path starts with `sdk/tests/` (condition b)
4. If conditions a and b fail, check for any `generated`, `v2`, or `models` directory components (conditions c, d, e) in order
5. If none of the above, check if filename ends with `.py` (condition f)
6. Default to `@example/core` if all conditions fail

## Retrieved Lessons
- **CO-co03-h08**: Immediate `payments` directory check for team assignment
- **ordered-path-evaluation**: Sequential condition evaluation framework (a → b → c → d → e → f)
- **CO-co03-h02**: `v2` directory component evaluation for `@example/sdk-tooling`
- **CO-co03-h15**: Correctly prioritizes `v2` directory over `.py` extension in evaluation sequence

## Execution Checklist
1. Split path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` into components: `["sdk", "src", "orders", "v2", "custom", "codecs", "dispatch_codec.py"]`
2. Check condition a: Is directory immediately after `sdk/src/` exactly `payments`? No (it's `orders`)
3. Check condition b: Does path start with `sdk/tests/`? No (it starts with `sdk/src/`)
4. Check condition c: Does any directory component equal `generated`? No
5. Check condition d: Does any directory component equal `v2`? Yes (found at index 3)
6. Assign to `@example/sdk-tooling` based on condition d

## Cautions
- Strictly follow evaluation order: a → b → c → d → e → f
- `v2` directory takes precedence over `.py` extension in evaluation sequence
- Default to `@example/core` only when all conditions fail
- Never override condition a with other patterns if it applies

Current observations and environment feedback always override this skill.