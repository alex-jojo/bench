# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership into one of four teams based on path structure and filename patterns.

## Possible Strategies
1. Check if the path contains 'payments' directory immediately after 'sdk/src/' or 'sdk/tests/' (condition a)
2. Verify if the path starts with 'sdk/tests/' (condition b)
3. Detect presence of 'generated', 'v2', or 'models' directories at any depth (conditions c/d/e)
4. Confirm filename ends with '.py' as a fallback (condition f)

## Retrieved Lessons
- payments-directory-check: Prioritize checking for 'payments' directories in the path structure before evaluating other patterns.

## Execution Checklist
- Check if the path starts with 'sdk/src/payments/' or 'sdk/tests/payments/' (condition a)
- If true, select '@example/payments' as the team owner
- If false, check if the path starts with 'sdk/tests/' (condition b)
- If true, select '@example/quality' as the team owner
- If false, check for presence of 'generated'/'v2'/'models' directories (conditions c/d/e)
- If true, select '@example/sdk-tooling' as the team owner
- If false, check if filename ends with '.py' (condition f)
- If true, select '@example/core' as the team owner

## Cautions
- Assumes directory structure follows standard conventions
- May fail if paths use non-standard naming or nested directory structures
- Conditions are evaluated in order, with earlier conditions taking priority over later ones

Current observations and environment feedback always override this skill.