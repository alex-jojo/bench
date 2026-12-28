# Path-Based Team Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign team ownership to SDK source files based on directory structure and filename rules using prioritized condition checks.

## Possible Strategies
1. Check if the directory after "sdk/src/" is "payments" (condition a)
2. Check if the path starts with "sdk/tests/" (condition b)
3. Check for "generated" directory (condition c)
4. Check for "v2" directory (condition d)
5. Check for "models" directory (condition e)
6. Check if filename ends with ".py" (condition f)

## Retrieved Lessons
- Prioritize directory structure over filename extensions (path-based-team-assignment)
- "v2" directory component maps to @example/core team (CO-co05-h18)
- Strict condition priority order is critical (CO-co05-h06)

## Execution Checklist
- Check if path starts with "sdk/src/": yes
- Check if directory after "sdk/src/" is "payments": no (directory is "orders")
- Check if path starts with "sdk/tests/": no
- Check if contains "generated" directory: no
- Check if contains "v2" directory: yes (in "orders/v2/...")
- Assign team based on condition d: @example/core

## Cautions
- Conditions must be evaluated in strict priority order
- "v2" directory in subdirectories satisfies condition d
- Filename extension (.py) only affects condition f when all other conditions fail
- Default team (@example/core) applies only when none of the conditions are met

Current observations and environment feedback always override this skill.