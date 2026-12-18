# Determine Codeowners Ownership

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify the correct team for file paths by evaluating conditions in priority order: payments module paths, test paths, generated/v2/models directories, and finally .py files.

## Possible Strategies
1. Check if path matches payments module (a) - highest priority
2. Check for generated/v2/models directories (c/d/e) - middle priority
3. Check if path is a test file (b) - lower priority
4. Default to .py file handler (f) - lowest priority

## Retrieved Lessons
- Payments module paths (condition a) take precedence over all other conditions
- Generated directories (c) override test directories (b)
- .py files require separate handling (condition f)
- Paths starting with sdk/tests/payments/ use payments ownership logic

## Execution Checklist
- Split path into components: ["sdk", "tests", "payments", "v2", "generated", "models", "refund.test.ts"]
- Check if second directory after sdk is "payments" → yes (condition a)
- Confirm no filename ends with .py → no (condition f)
- Verify no generated/v2/models directories override (condition c/d/e) → these directories exist but condition a already applies
- Confirm path starts with sdk/tests/ → yes (condition b) but overridden by condition a

## Cautions
- Condition order is critical: payments module paths override test paths
- Generated directories (c) do not override condition a
- .py files require separate handling
- Test paths (b) only apply when payments module is not present

Current observations and environment feedback always override this skill.