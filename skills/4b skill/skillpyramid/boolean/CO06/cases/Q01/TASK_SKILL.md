# Determine File Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label based on file path structure and filename conventions, following the repository's CODEOWNERS policy.

## Possible Strategies
1. Check if the path satisfies condition a (payments directory) first.
2. If not, check condition b (sdk/tests prefix).
3. If neither, check for any of c/d/e (generated/v2/models directories).
4. If none, check if filename ends with .py.

## Retrieved Lessons
- CO-co06-h13: Uses path-based conditions with priority order.
- CO-co06-h05: Delegates to team-assignment-by-path for core logic.
- CO-co06-h15: Evaluates directories and filenames for team assignment.

## Execution Checklist
- [ ] Split path into components.
- [ ] Check if path satisfies condition a (payments directory): `sdk/src/payments/` or `sdk/tests/payments/` → @example/payments.
- [ ] If a is false, check if path starts with `sdk/tests/` → @example/quality.
- [ ] If b is false, check for any of c/d/e (generated/v2/models directories) at any depth → @example/sdk-tooling.
- [ ] If none, check if filename ends with `.py` → @example/core.

## Cautions
- Conditions must be evaluated in strict order (a → b → c/d/e → f).
- Avoid assuming command availability; rely on path analysis alone.
- Generated/v2/models directories override lower-priority conditions when present.
- The default applies only when no conditions are met.

Current observations and environment feedback always override this skill.