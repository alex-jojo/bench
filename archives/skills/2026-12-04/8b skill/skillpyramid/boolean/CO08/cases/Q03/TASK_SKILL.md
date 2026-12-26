# Codeowners Team Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership by evaluating path components against ordered conditions mapping to team policies.

## Possible Strategies
1. Split the path into components and check for 'payments' directory immediately after 'sdk/src/' or 'sdk/tests/'
2. Verify if path starts with 'sdk/tests/'
3. Detect presence of 'generated', 'v2', or 'models' directories at any depth
4. Use filename extension as fallback

## Retrieved Lessons
- Use 'payments' directory position as primary ownership indicator when path starts with 'sdk/src/payments/' or 'sdk/tests/payments/'
- Other directory markers (generated, v2, models) are secondary and only apply if primary conditions fail

## Execution Checklist
- Split path into components: ["sdk", "src", "payments", "v1", "generated", "codecs", "refund_codec.py"]
- Check if third component is 'payments' after 'sdk/src/' - Yes
- Confirm path does not start with 'sdk/tests/' - No
- Verify no other directory markers override condition a - No
- Use default label if all conditions fail - Not needed

## Cautions
- Prioritize condition a over other directory markers
- Ensure accurate path splitting before evaluation
- Do not apply 'generated' or 'models' overrides when condition a is satisfied

Current observations and environment feedback always override this skill.