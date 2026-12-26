---
name: CO-co07-h02
description: |
  Provisional Skill for Path-to-Team Mapping with Payments Delegation
---

### Provisional Skill for Path-to-Team Mapping with Payments Delegation

**Observation:**  
For the path `sdk/tests/orders/v1/custom/codecs/test_dispatch_codec.py`, the correct label was `@example/quality`. This aligns with the rule that **paths starting with `sdk/tests/`** are assigned to `@example/quality`.

**Rule Established:**  
- **Condition 1:** If the path starts with `sdk/tests/` → assign to `@example/quality`.  
  (Supported by trajectory ID: `H02`)

**Unresolved Alternatives:**  
- Other conditions (e.g., presence of `generated`, `v2`, or `models` in the path) were not tested in this case.  
- The default team (`@example/core`) remains untested unless no other conditions apply.

**Instance-Specific Guidance:**  
- Prioritize paths starting with `sdk/tests/` for `@example/quality`.  
- For paths not matching this, check for `generated`, `v2`, or `models` directories to assign to `@example/sdk-tooling`.  
- [reuse skill: sdk-path-to-payments-team | when: payments module detection | provides: @example/payments assignment]  
- Default to `@example/core` if none of the above apply.

## Purpose
Determine the owning team for files in the `sdk/tests/` directory, with delegation to a specialized skill for `payments` module detection.

## When to Use
When evaluating file ownership for paths that start with `sdk/tests/` or require `payments` module detection.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration

## Workflow
1. Check if the path starts with `sdk/tests/`
2. If true, assign the team `@example/quality` unconditionally
3. [reuse skill: sdk-path-to-payments-team | when: payments module detection | provides: @example/payments assignment]
4. If no match, check for `generated`, `v2`, or `models` directories to assign to `@example/sdk-tooling`
5. Default to `@example/core` if none of the above apply

## Verification
Confirm the path starts with `sdk/tests/` for `@example/quality` assignments, and that the `sdk-path-to-payments-team` skill correctly handles `payments` module detection.

## Constraints / Guardrails
- This rule applies only when `sdk/tests/` is the immediate prefix
- Delegation to `sdk-path-to-payments-team` handles `payments` module detection exclusively
- Does not consider generated files, versioned directories, or model files in this context
- Overrides all other potential team assignments for these paths

## Output
Team label `@example/quality` for qualifying `sdk/tests/` paths, with delegation to `sdk-path-to-payments-team` for `payments` module detection
