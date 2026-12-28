# Determine Team for File Paths

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct team for a file path by evaluating directory and filename patterns against predefined rules.

## Possible Strategies
Evaluate the file path against conditions a-e in order. Condition a (payments directory) takes precedence over other conditions. If none apply, use the default team.

## Retrieved Lessons
- CO-co11-h18: Path-based evaluation order (a → b → c → d → e)
- CO-co11-h12: Directory analysis for payments and models
- CO-co11-h08: Team mapping to @example/payments for payments directories

## Execution Checklist
1. Check if path starts with `sdk/src/payments/` (condition a) → team = @example/payments
2. If not, check if path starts with `sdk/tests/` (condition b) → team = @example/payments
3. If not, check if any directory contains `generated` (condition c) → team = @example/sdk-tooling
4. If not, check if any directory contains `v2` (condition d) → team = @example/core
5. If not, check if any directory contains `models` (condition e) → team = @example/core
6. Default: @example/core

## Cautions
- Conditions must be checked in strict order (a → b → c → d → e)
- Avoid overwriting higher-priority conditions (e.g., a overrides e)
- Verify filename endings for condition f (`.py`) only if no other conditions apply
- Current observations always override this skill

Current observations and environment feedback always override this skill.