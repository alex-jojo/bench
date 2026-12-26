# File Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team to a file path based on hierarchical directory conditions and filename patterns.

## Possible Strategies
1. Check if path matches payments module (a)
2. Check if path is in tests directory (b)
3. Check for generated/v2/models directories (c/d/e)
4. Check filename extension (f)

## Retrieved Lessons
- Use hierarchical priority of path conditions to determine team ownership
- Conditions are evaluated in strict priority order
- Overlapping conditions (e.g., sdk/tests/payments/) are resolved by the priority order

## Execution Checklist
- Check if path starts with sdk/tests/payments/ → team is @example/payments
- Check if path starts with sdk/tests/ (but not payments) → team is @example/quality
- Check if any directory component is generated/v2/models → team is @example/sdk-tooling
- Default: If none of the above conditions apply → team is @example/core

## Cautions
- Condition order is critical for correct team assignment
- Default case handles paths not matching any specific pattern
- Filename extensions only apply when no directory conditions match

Current observations and environment feedback always override this skill.