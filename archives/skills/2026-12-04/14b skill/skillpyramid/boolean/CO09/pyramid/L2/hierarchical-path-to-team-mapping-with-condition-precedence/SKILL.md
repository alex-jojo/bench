---
name: hierarchical-path-to-team-mapping-with-condition-precedence
description: |
  Abstract pattern for evaluating file paths through hierarchical condition precedence: payments module > tests path > generated/v2/models + .py > default
---

# Hierarchical Path-to-Team Mapping with Condition Precedence

## Purpose
Define a reusable evaluation framework for determining team ownership based on file path structure using explicit condition precedence rules

## When to Use
When implementing path-to-team mapping logic in repositories with nested directory structures and multiple ownership criteria

## Inputs / Expected Context
- File path string
- Directory structure with potential components: payments, tests, generated, v2, models
- File extension (particularly .py files)

## Workflow
1. **Payments Module Check**  
   Evaluate if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`  
   - If true → delegate to [reuse skill: CO-co09-h01 | when: payments module | provides: payments team assignment]

2. **Test Path Check**  
   If payments module condition is false, check if path starts with `sdk/tests/`  
   - If true → delegate to [reuse skill: CO-co09-h03 | when: test path | provides: quality team assignment]

3. **Generated/Model Code Check**  
   If neither payments nor test path conditions are met, check if any directory component is `generated`, `v2`, or `models` AND file ends with `.py`  
   - If true → delegate to [reuse skill: CO-co09-h06 | when: generated/v2/models + .py | provides: sdk-tooling assignment]

4. **Default Assignment**  
   If all conditions fail → delegate to [reuse skill: CO-co09-h09 | when: no matching conditions | provides: core team assignment]

## Verification
- Confirm that payments module condition takes precedence over all other conditions  
- Validate that test path condition only applies when payments module condition is false  
- Ensure generated/v2/models + .py condition only triggers when higher conditions are false  
- Verify default assignment only applies when no other conditions match  

## Constraints / Guardrails
- Condition evaluation must follow strict hierarchical order: a → b → c/d/e+f → default  
- Lower-level skills must be called in sequence without skipping conditions  
- Default assignment should only be used as a final fallback  
- Directory depth and nested components must be evaluated according to defined rules  

## Output
Team ownership label from [@example/payments, @example/quality, @example/sdk-tooling, @example/core] based on hierarchical condition evaluation
