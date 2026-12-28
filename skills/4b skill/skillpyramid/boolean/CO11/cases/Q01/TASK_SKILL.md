# Determine Team for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on structured path analysis and condition prioritization.

## Possible Strategies
1. Check if the path meets condition a (payments directory under sdk/tests/).
2. If not, check condition b (path starts with sdk/tests/).
3. If not, check condition c (directory contains generated).
4. If not, check condition d (directory contains v2).
5. If not, check condition e (directory contains models).
6. If none apply, default to core.

## Retrieved Lessons
- Condition a takes precedence over other conditions (CO-co11-h02)
- Generated/models directories are evaluated only if earlier conditions fail (CO-co11-h18)
- Test files in payments directory are assigned to payments team (CO-co11-h11)

## Execution Checklist
1. Split path into components: ["sdk", "tests", "payments", "v1", "generated", "models", "test_refund.py"]
2. Check if "payments" directory exists immediately after "sdk/tests/":
   - Yes (path starts with "sdk/tests/payments/")
   - Condition a is true → team is @example/payments
3. No further conditions need evaluation

## Cautions
- Conditions must be checked in strict order (a → b → c → d → e)
- Filename extensions (like .py) only matter if all earlier conditions fail
- The payments directory under tests always overrides other conditions
- Generated/models directories are only evaluated when a and b are false

Current observations and environment feedback always override this skill.