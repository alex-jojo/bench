# File Ownership Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Code ownership assignment based on path structure and repository rules

## Possible Strategies
Evaluate path conditions in order: check for payments module, then test directory structure, then generated/v2/models presence, defaulting to core if none match

## Retrieved Lessons
- CO-co06-h12: File ownership determination based on path components and team labels
- CO-co06-h04: Path-to-team mapping using directory structure analysis
- CO-co06-h16: Payments module ownership identification
- CO-co06-h02: Generated/v2/.py files map to @example/sdk-tooling
- CO-co06-h19: Paths with `sdk/tests/` and `generated` map to @example/core

## Execution Checklist
1. Split path on `/` and identify components
2. Check if directory immediately after `sdk/src/` or `sdk/tests/` is `payments` (condition a)
3. If not, check if path starts with `sdk/tests/` (condition b)
4. If not, check for presence of `generated`, `v2`, or `models` at any depth (conditions c/d/e)
5. Assign team based on first matching condition:
   - Condition a → @example/payments
   - Condition b → @example/quality
   - Conditions c/d/e → @example/sdk-tooling
   - Default → @example/core

## Cautions
- Must strictly follow evaluation order of conditions
- Default team assignment requires no condition matches
- Filenames with .ts extensions may not trigger .py-specific rules
- `v2` presence does not override `sdk/tests/` paths

Current observations and environment feedback always override this skill.