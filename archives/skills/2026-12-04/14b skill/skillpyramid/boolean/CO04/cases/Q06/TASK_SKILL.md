# Codeowners Path Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into CODEOWNERS teams based on directory structure and naming conventions.

## Possible Strategies
Evaluate path conditions in priority order: 
1. Check for payments module (sdk/src/payments/ or sdk/tests/payments/)
2. Check for test directories (sdk/tests/)
3. Check for generated/models/v2 directories at any depth
4. Default to @example/core if no conditions match

## Retrieved Lessons
- **payments-path-rule**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` are assigned to @example/payments regardless of deeper directories or file extensions.
- **CO-co04-h11**: Confirmed that `sdk/src/payments/` paths take precedence over other conditions like `v1`, `generated`, or `.ts` extensions.
- **CO-co04-h09**: Reinforces that condition a (payments directory) overrides other markers like `generated` or `v2`.

## Execution Checklist
1. Split path into components: `sdk/src/payments/v1/generated/codecs/refund_codec.ts` → ["sdk", "src", "payments", "v1", "generated", "codecs", "refund_codec.ts"]
2. Check condition a: Is the directory immediately after `sdk/src/` exactly `payments`? ✅ Yes
3. Assign @example/payments immediately (condition a takes precedence over all other conditions)
4. Ignore deeper components like `v1`, `generated`, or file extension `.ts` as per rule a

## Cautions
- Never evaluate conditions c/d/e if condition a is satisfied
- File extensions (like .ts) are irrelevant when condition a applies
- Only use default @example/core when no conditions a/b/c/d/e are met

Current observations and environment feedback always override this skill.