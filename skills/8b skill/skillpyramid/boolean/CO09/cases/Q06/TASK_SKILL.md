# File Ownership Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file ownership based on path patterns using priority conditions and CODEOWNERS policy.

## Possible Strategies
1. Check if path matches payments directory pattern (sdk/src/payments/ or sdk/tests/payments/)
2. If not, check if path starts with sdk/tests/
3. If not, evaluate generated/v2/models directories
4. If not, check if filename ends with .py
5. Default to core team if none apply

## Retrieved Lessons
- Prioritize payments directory check (condition a) over test paths (condition b)
- Quality team owns test paths not matching payments directory
- SDK tooling owns paths with generated/models directories when payments check fails
- Python files (.py) follow specific ownership rules

## Execution Checklist
1. Split path into components: sdk/tests/orders/v1/generated/models/test_dispatch.py
2. Check condition a: Directory after sdk/tests/ is 'orders' ≠ 'payments' → false
3. Check condition b: Path starts with sdk/tests/ → true
4. Apply condition b result: @example/quality
5. Skip generated/models check since condition b is met

## Cautions
- Always evaluate condition a before condition b
- Generated/models checks only occur if payments/test conditions fail
- .py files follow separate rules when other conditions are not met
- Default to @example/core only when all conditions fail

Current observations and environment feedback always override this skill.