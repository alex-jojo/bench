# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership based on file path analysis using CODEOWNERS policy conditions

## Possible Strategies
1. Split the path into components and evaluate conditions in order
2. Check for payments directory immediately after sdk/src or sdk/tests
3. Verify if path starts with sdk/tests
4. Detect presence of generated/v2/models directories at any depth
5. Use filename extension as default condition

## Retrieved Lessons
- Prioritize payments directory detection for paths under sdk/src/payments/ or sdk/tests/payments/
- Conditions must be evaluated in strict order (a → b → c/d/e → f)

## Execution Checklist
- Split path into components: ["sdk", "src", "payments", "v1", "custom", "codecs", "refund_codec.py"]
- Check if directory immediately after sdk/src or sdk/tests is exactly "payments" (condition a) → True
- Confirm path does not start with sdk/tests (condition b) → False
- Verify no generated/v2/models directories at any depth (conditions c/d/e) → False
- Check filename extension (condition f) → False
- Apply default team (@example/core) → Overridden by condition a

## Cautions
- Ensure path splitting correctly handles slashes and components
- Conditions must be evaluated in strict order; do not skip or reorder
- Verify that "payments" directory is immediately after sdk/src or sdk/tests
- Avoid overriding condition a with other directory checks

Current observations and environment feedback always override this skill.