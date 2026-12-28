# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to a file based on its path structure using conditional analysis of directory components and filename patterns.

## Possible Strategies
1. Split the file path into components and evaluate conditions in priority order (a > b > c > d > e > f)
2. Check if the path meets condition a (payments directory after sdk/src/ or sdk/tests/)
3. If not, check condition b (path starts with sdk/tests/)
4. If not, check for directory components matching generated, v2, or models
5. If none match, use default @example/core

## Retrieved Lessons
- Condition a takes precedence over condition b
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "models" directory components at any depth do not override condition a
- Filename extensions are secondary to directory structure

## Execution Checklist
- Split path into components: ["sdk", "tests", "payments", "v1", "custom", "models", "refund.test.ts"]
- Check condition a: "payments" directory immediately after "sdk/tests/" → TRUE
- Apply team ownership from condition a → @example/payments
- No conflicting conditions found
- No filename pattern (".py") match needed

## Cautions
- Conditions must be evaluated in strict priority order
- "payments" directory must be immediately after "sdk/src/" or "sdk/tests/"
- "generated", "v2", and "models" directories at any depth do not override condition a
- Filename extensions are only used if no directory conditions are met
- Current observations and feedback always override this skill