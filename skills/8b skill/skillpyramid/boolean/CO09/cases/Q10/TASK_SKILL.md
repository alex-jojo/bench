# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership categories based on directory structure and filename patterns using priority conditions.

## Possible Strategies
1. Check if path matches payments directory pattern (sdk/src/payments/ or sdk/tests/payments/)
2. If not, check if path starts with sdk/tests/ (test paths)
3. Evaluate generated/v2/models patterns if higher-priority conditions fail
4. Use default for unmatched paths

## Retrieved Lessons
- Use payments-directory-check first to validate condition a
- Test paths (condition b) get quality team ownership when payments check fails
- Generated/v2/models patterns (conditions c/d/e) only apply if higher-priority conditions fail
- .py files (condition f) follow same priority rules as other paths

## Execution Checklist
- Split path into components: ["sdk", "tests", "orders", "v2", "generated", "models", "test_dispatch.py"]
- Check if directory after sdk/tests/ is payments → "orders" ≠ "payments" → condition a fails
- Check if path starts with sdk/tests/ → yes → condition b applies
- Confirm no higher-priority conditions are met
- Return @example/quality for test paths not matching payments directory

## Cautions
- Conditions are evaluated in order: a → b → c/d/e → default
- Generated/v2/models patterns only apply if higher-priority conditions fail
- Test paths (sdk/tests/) get quality team ownership when payments check fails
- Default applies only when no conditions match

Current observations and environment feedback always override this skill.