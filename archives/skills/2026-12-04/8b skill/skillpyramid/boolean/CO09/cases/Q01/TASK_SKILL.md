# Codeowners Team Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify file paths into team ownership labels using priority-based path conditions

## Possible Strategies
1. Check if path matches sdk/src/payments/ or sdk/tests/payments/ (highest priority)
2. If not, check for sdk/tests/ prefix (second priority)
3. If not, check for generated/v2/models directories (third priority)
4. Default to .py file handling if no conditions match

## Retrieved Lessons
- Payments directory paths (sdk/src/payments/ or sdk/tests/payments/) always map to @example/payments
- Generated/models/v2 directories require payments directory check to be false
- SDK test paths (starting with sdk/tests/) map to @example/quality unless they match payments pattern
- .py files default to @example/core if no other conditions apply

## Execution Checklist
- Check if path starts with sdk/src/payments/ or sdk/tests/payments/:
  - If yes → return @example/payments
- If not, check if path starts with sdk/tests/:
  - If yes → return @example/quality
- If not, check for presence of generated/v2/models directories at any depth:
  - If found → return @example/sdk-tooling
- If no conditions match and filename ends with .py:
  - Return @example/core

## Cautions
- Always evaluate conditions in strict priority order
- Generated/models/v2 directories only override if higher priority conditions fail
- .py files only trigger default behavior if no other conditions apply
- Never assume directory depth or file purpose - strictly follow path patterns

Current observations and environment feedback always override this skill.