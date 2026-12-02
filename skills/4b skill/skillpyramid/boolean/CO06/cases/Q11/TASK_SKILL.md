# Determine Team Ownership by Path

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct team label (`@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core`) based on the file path structure using directory and filename rules.

## Possible Strategies
1. Check if the path meets condition **a** (payments directory under `sdk/src/` or `sdk/tests/`).  
2. If not, check condition **b** (path starts with `sdk/tests/`).  
3. If not, check condition **c** (directory contains `generated`).  
4. If not, check condition **d** (directory contains `v2`).  
5. If not, check condition **e** (directory contains `models`).  
6. If none apply, default to `@example/core`.

## Retrieved Lessons
- **CO-co06-h04**: Paths starting with `sdk/tests/` are assigned to `@example/quality` unless they meet condition **a** (payments directory).  
- **CO-co06-h06**: `payments` directories under `sdk/tests/` override other conditions and map to `@example/payments`.  
- **CO-co06-h10**: `generated` directories map to `@example/sdk-tooling`, `v2` to `@example/core`, and `models` to `@example/core`.

## Execution Checklist
- **Check condition a**: Does the path contain a `payments` directory immediately after `sdk/src/` or `sdk/tests/`?  
  - For `sdk/tests/payments/...`, **yes** → assign `@example/payments`.  
- **Else check condition b**: Does the path start with `sdk/tests/`?  
  - For `sdk/tests/payments/...`, **yes** but condition a already applies.  
- **Else check condition c**: Does the path contain a `generated` directory?  
  - For `sdk/tests/payments/v2/generated/...`, **yes** but condition a already applies.  
- **Else check condition d**: Does the path contain a `v2` directory?  
  - For `sdk/tests/payments/v2/...`, **yes** but condition a already applies.  
- **Else check condition e**: Does the path contain a `models` directory?  
  - Not applicable here.  
- **Default**: If no conditions apply, assign `@example/core`.

## Cautions
- **Condition a takes precedence** over all other conditions.  
- **Filename suffix (.py)** only overrides if no directory conditions apply (e.g., `sdk/tests/non_payments.py` → `@example/quality`).  
- Always evaluate conditions in strict order (a → b → c → d → e → f).  
- The path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` satisfies condition a and maps to `@example/payments`.  
Current observations and environment feedback always override this skill.