# Team Assignment by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns teams to file paths using a rule-based approach with delegated path analysis.

## Possible Strategies
Evaluate the path against conditions a, b, c, d, e, f in order. If none apply, use default. Conditions check directory structure and filename.

## Retrieved Lessons
- CO-co06-h13: Uses path-based conditions to determine team ownership.
- CO-co06-h05: Delegates team assignment based on file path conditions.
- CO-co06-h15: Uses reusable path-evaluation skill for team assignment.
- CO-co06-h01: Delegates team assignment logic to team-assignment-by-path skill.
- CO-co06-h02: Delegates team assignment logic to shared skill based on file path conditions.
- CO-co06-h03: Uses team-assignment-by-path skill to determine team based on file path conditions.

## Execution Checklist
1. Check if path meets condition a (payments directory): `sdk/src/payments/` or `sdk/tests/payments/` → **false** (path is `sdk/src/orders/...`).
2. Check if path starts with `sdk/tests/` → **false** (path is `sdk/src/...`).
3. Check if any directory component is `generated` → **false** (directories are `sdk/src/orders/v1/custom/codecs`).
4. Check if any directory component is `v2` → **false** (directory has `v1`).
5. Check if any directory component is `models` → **false** (no `models` in path).
6. Check if filename ends with `.py` → **true** (`dispatch_codec.py` ends with `.py`).

## Cautions
- Conditions are evaluated in order. Default is used if none apply.
- `generated`, `v2`, and `models` directories override lower-priority conditions when present.
- The default applies only when no conditions are met.
- Current observations and environment feedback always override this skill.