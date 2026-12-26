# Payments Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for a file path based on directory structure using prioritized conditions.

## Possible Strategies
1. Check if the path meets condition a (payments directory after sdk/src/ or sdk/tests/)
2. If a is false, check if path starts with sdk/tests/ → assign to @example/quality
3. If a and b are false, check for generated, v2, or models directories → assign to @example/sdk-tooling
4. If none of the above, assign to @example/core

## Retrieved Lessons
- Payments directory immediately after sdk/src/ or sdk/tests/ takes precedence
- sdk/tests/ paths are assigned to @example/quality when payments directory is absent
- generated/v2/models directories in any depth override later conditions
- .py files are only relevant if no other conditions are met

## Execution Checklist
1. Split path into components: ["sdk", "tests", "payments", "v2", "generated", "codecs", "test_refund_codec.py"]
2. Check if "payments" is immediately after sdk/src/ or sdk/tests/ → yes (sdk/tests/payments/)
3. Apply condition a → team is @example/payments
4. Verify no higher priority conditions override this decision

## Cautions
- Conditions must be evaluated in strict order: a → b → c/d/e → default
- Multiple directory components (v2, generated) do not override condition a
- .py filename is only relevant if no other conditions are met
- Always check for exact directory structure matching, not just presence of components

Current observations and environment feedback always override this skill.