# Determine Team Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on structured path conditions and CODEOWNERS policy.

## Possible Strategies
1. Check if path matches sdk/src/payments/ or sdk/tests/payments/ (condition a)
2. Verify if path starts with sdk/tests/ (condition b)
3. Check for directory components matching generated/v2/models (conditions c/d/e)
4. Confirm filename ends with .py (condition f)

## Retrieved Lessons
- Prioritize condition a for paths containing "payments" in the immediate directory after sdk/
- Test paths under sdk/tests/payments/ always map to @example/payments despite containing "test" in filename
- Avoid using filename extensions (.py/.ts) for ownership determination
- Explicitly override conditions c/d/e for paths containing "payments" directory

## Execution Checklist
- Split path into components: ["sdk", "tests", "payments", "v1", "custom", "codecs", "refund_codec.test.ts"]
- Check if second directory after sdk is exactly "payments" → YES
- Confirm path starts with sdk/tests/payments/ → YES
- Verify no generated/v2/models directories in path → NO
- Check filename extension → .test.ts (condition f not required for ownership)
- Apply condition a priority rule → @example/payments

## Cautions
- Condition a strictly overrides other conditions even if generated/v2/models directories exist
- Test files under sdk/tests/payments/ always belong to payments team
- Do not use filename extensions for ownership determination
- Ensure path structure matches exact directory components for condition a

Current observations and environment feedback always override this skill.