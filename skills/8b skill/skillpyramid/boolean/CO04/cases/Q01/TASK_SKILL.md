# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on hierarchical directory conditions and filename patterns matching the CODEOWNERS policy.

## Possible Strategies
1. Split the file path into components using `/` as delimiter
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition a)
3. If not, check if the path starts with `sdk/tests/` (condition b)
4. If not, check for any directory components being `generated`, `v2`, or `models` at any depth (conditions c/d/e)
5. If none match, use the default team assignment

## Retrieved Lessons
- Prioritize condition a (payments directory) over condition b (sdk/tests prefix)
- Treat `generated`, `v2`, and `models` directories as equal priority for team assignment
- Filename extensions like `.ts` or `.py` are only relevant if explicitly tied to a condition

## Execution Checklist
- Split path into components: ["sdk", "src", "payments", "v1", "generated", "models", "refund.ts"]
- Check condition a: Path starts with `sdk/src/payments/` → True
- Apply team @example/payments (condition a takes priority)
- Skip subsequent conditions since a higher-priority condition already matched

## Cautions
- Ensure path components are correctly split before evaluation
- Do not consider filename extensions unless explicitly required by a condition
- The default team (@example/core) only applies if all conditions fail

Current observations and environment feedback always override this skill.