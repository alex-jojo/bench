# Determine Team for Test Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Delegates path-based team determination to a reusable capability following the correct condition evaluation order.

## Possible Strategies
Evaluate the file path against prioritized conditions: 
1. Check if the path meets condition a (payments directory) 
2. Check if the path meets condition b (tests directory) 
3. Check if the path contains a generated directory 
4. Check if the path contains a v2 directory 
5. Check if the path contains a models directory 
6. Use the default team if none of the conditions are met

## Retrieved Lessons
- CO-co11-h19: Payments directory takes precedence over tests directory
- CO-co11-h18: Test files in payments directory are assigned to payments team
- CO-co11-h11: Test files in sdk/tests/ directory are evaluated against payments directory first

## Execution Checklist
1. Check if path starts with `sdk/tests/payments/` (condition a) → @example/payments
2. If not, check if path starts with `sdk/tests/` (condition b) → @example/payments
3. If not, check if any directory contains `generated` (condition c) → @example/sdk-tooling
4. If not, check if any directory contains `v2` (condition d) → @example/core
5. If not, check if any directory contains `models` (condition e) → @example/core
6. Default: @example/core

## Cautions
- Conditions must be evaluated in exact order (a → b → c → d → e)
- Directory components must be checked at any depth, not just immediate parents
- Test files in payments directory always take precedence over other conditions
- Filename ending with .py is only relevant if no other conditions are met

Current observations and environment feedback always override this skill.