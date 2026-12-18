# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on directory structure and filename patterns as defined by the repository's CODEOWNERS policy.

## Possible Strategies
1. Split the file path into directory components and identify the filename
2. Check if the path matches condition a (payments directory immediately after sdk/src/ or sdk/tests/)
3. If condition a is met, assign to @example/payments
4. If not, check condition b (path starts with sdk/tests/)
5. If neither a nor b apply, check for generated/v2/models directories at any depth (conditions c/d/e)
6. If none apply, default to @example/core

## Retrieved Lessons
- Condition a takes priority over all other conditions
- The presence of "generated" directories does not override condition a
- Filename extensions (.py/.ts) are only relevant if no directory conditions are met

## Execution Checklist
- Split path into components: ["sdk", "src", "payments", "v1", "generated", "codecs", "refund_codec.ts"]
- Check if "payments" is immediately after "sdk/src/" or "sdk/tests/": YES
- Apply condition a: Assign to @example/payments
- Skip remaining conditions since condition a was satisfied

## Cautions
- Always evaluate conditions in the specified order
- The presence of "generated" directories does not change team ownership if condition a is met
- The filename extension (.ts in this case) is irrelevant here

Current observations and environment feedback always override this skill.