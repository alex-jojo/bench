# Codeowners Team Identification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identifies team ownership for files based on path analysis using priority conditions and CODEOWNERS policy.

## Possible Strategies
1. Check if path matches payments directory pattern (sdk/src/payments/ or sdk/tests/payments/)
2. If not, check if path starts with sdk/tests/ and contains generated/v2/models directories
3. Default to core team if no conditions are met

## Retrieved Lessons
- Payments directory paths (a) always map to @example/payments
- SDK test paths (b) without payments prefix map to @example/quality
- Generated/v2/models directories (c/d/e) influence team selection when payments condition fails
- Python files (f) default to @example/core if no other conditions apply

## Execution Checklist
- [Check] Does path start with sdk/src/payments/ or sdk/tests/payments/?
  - If yes → @example/payments
- [Check] Does path start with sdk/tests/ and not match payments directory?
  - If yes → @example/quality
- [Check] Does path contain generated/v2/models directories at any depth?
  - If yes → @example/sdk-tooling
- [Check] Does filename end with .py?
  - If yes → @example/core (only if no prior conditions met)

## Cautions
- Always evaluate conditions in priority order (a → b → c/d/e → f)
- Generated/v2/models directories only affect team selection when payments condition fails
- Python files default to core team only if no other conditions apply
- Ensure path splitting correctly identifies directory components

Current observations and environment feedback always override this skill.