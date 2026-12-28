# Code Owner Determination by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the team ownership for a file path using directory structure analysis and condition prioritization.

## Possible Strategies
1. Check if the path satisfies condition a (payments directory after sdk/src/)
2. If not, check if the path starts with sdk/tests (condition b)
3. If not, check for any of c (generated), d (v2), or e (models) directories at any depth
4. Default to core team if no conditions are met

## Retrieved Lessons
- Condition a takes precedence over other conditions
- Generated/v2/models directories override lower-priority conditions when present
- The default applies only when no conditions are met

## Execution Checklist
- Split path into components: ["sdk", "src", "payments", "v2", "generated", "models", "refund.py"]
- Check if "payments" is immediately after "sdk/src/": ✅ True
- Determine team from "payments" directory: @example/payments
- No need to check subsequent conditions as a is satisfied

## Cautions
- Conditions must be evaluated in strict order
- Generated/v2/models checks only apply if a/b are false
- Current observations and environment feedback always override this skill