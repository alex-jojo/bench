# Codeowners Path-to-Team Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign file paths to the correct CODEOWNERS team label using priority-based path evaluation rules.

## Possible Strategies
Evaluate path components against priority-based conditions (a > b > c/d/e > f) in sequence, applying the first matching rule to assign ownership.

## Retrieved Lessons
- **CO-co11-h08**: Priority-based mapping for payments directories - Assign `@example/payments` when the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.
- **CO-co11-h12**: Specific handling for `sdk/tests/payments/` paths - Even if other conditions (like generated/models) are present, condition a takes precedence.
- **CO-co11-h02**: Test-related paths with generated/v2/models and .py files map to `@example/sdk-tooling`, but this is only evaluated if higher-priority conditions fail.

## Execution Checklist
1. **Split path**: Parse `sdk/tests/payments/v1/custom/codecs/refund_codec.test.ts` into components: `["sdk", "tests", "payments", "v1", "custom", "codecs", "refund_codec.test.ts"]`
2. **Check condition a**: 
   - The directory immediately after `sdk/tests/` is `payments` ✅
   - Assign `@example/payments` per priority hierarchy (condition a > all others)
3. **Skip lower conditions**: Since condition a is true, no need to evaluate b, c, d, e, or f
4. **Verify output**: Confirm label `@example/payments` is in allowed_values_for_label

## Cautions
- Strictly follow condition evaluation order (a > b > c/d/e > f)
- Default label `@example/quality` may require manual verification
- Avoid assuming team assignments not explicitly defined in rules

Current observations and environment feedback always override this skill.