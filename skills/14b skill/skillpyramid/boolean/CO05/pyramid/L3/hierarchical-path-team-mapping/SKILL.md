---
name: hierarchical-path-team-mapping
description: |
  Evaluate file path conditions in strict hierarchy to determine team ownership: payments > test suite > generated/v2/models > core.
---

# Hierarchical Path-to-Team Mapping

## Purpose
Determine team ownership for SDK files using a strict hierarchical evaluation of directory structure and file type conditions.

## When to Use
When evaluating file paths under `sdk/src/` or `sdk/tests/` to assign ownership to one of four teams: payments, quality, sdk-tooling, or core.

## Inputs / Expected Context
- File path under `sdk` directory
- Directory components (e.g., `payments`, `generated`, `v2`, `models`)
- Filename extension (e.g., `.py`, `.ts`)

## Workflow
1. **Payments Module Check (a)**  
   If directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`, assign to `@example/payments`  
   `[reuse skill: CO-co05-h01 | when: payments directory | provides: payments team mapping]`

2. **Test Suite Check (b)**  
   If path starts with `sdk/tests/` but not under `payments`, assign to `@example/quality`  
   `[reuse skill: CO-co05-h03 | when: test suite path | provides: quality team mapping]`

3. **Generated/Model/V2 Check (c/d/e)**  
   If any directory component is `generated`, `v2`, or `models` at any depth:  
   - If filename ends with `.py`, assign to `@example/sdk-tooling`  
   - Otherwise, assign to `@example/core`  
   `[reuse skill: CO-co05-h14 | when: generated/v2/models + .py | provides: sdk-tooling mapping]`  
   `[reuse skill: CO-co05-h16 | when: generated/v2/models in tests | provides: quality mapping]`

4. **Default Core Assignment**  
   If none of the above conditions apply, assign to `@example/core`  
   `[reuse skill: CO-co05-h02 | when: no matching conditions | provides: core fallback]`

## Verification
- Confirm condition evaluation order: a > b > c/d/e > core
- Validate that generated/v2/models directories override test suite paths
- Ensure filename extensions are only considered for sdk-tooling when combined with specific directories

## Constraints / Guardrails
- Strict precedence: payments > test suite > generated/v2/models > core
- Generated/v2/models directories override test suite ownership
- .py files with generated/models directories map to sdk-tooling
- Core is fallback only when no other conditions apply

## Output
Team ownership label: `@example/payments`, `@example/quality`, `@example/sdk-tooling`, or `@example/core` based on hierarchical condition matching
