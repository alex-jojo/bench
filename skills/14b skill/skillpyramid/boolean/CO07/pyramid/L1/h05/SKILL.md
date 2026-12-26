---
name: CO-co07-h05
description: |
  Provisional Skill for File Path to Team Assignment with Shared Rule
---

### Provisional Skill for File Path to Team Assignment with Shared Rule

**Observation:**  
In trajectory H05, the path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` was correctly labeled as `@example/payments`. The only true fact in this path is **c** ("A directory component is exactly `generated`").

**Rule Induction:**  
If a file path contains the directory component `generated` (fact **c**), assign it to `@example/payments`.

**Supporting Trajectory:**  
- H05: Confirmed that the presence of `generated` in the path maps to `@example/payments`.

**Unresolved Alternatives:**  
- This rule conflicts with the expectation that `generated` might map to `@example/sdk-tooling` (as seen in other examples). However, the feedback confirms `@example/payments` for this case, so the rule is provisionally accepted.  
- No other trajectories are available to test this rule further.  

**Instance-Specific Guidance:**  
For paths containing `generated` at any depth, assign to `@example/payments`. If conflicting evidence arises in future trajectories, re-evaluate the mapping.

[reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: unambiguous team assignment for payments module]

## Purpose
Determine team ownership for file paths by first checking if they fall under the `payments` module using a shared rule, and if not, fall back to checking for the presence of the `generated` directory component.

## When to Use
When evaluating file ownership for paths that may contain `generated` directory components or fall under the `payments` module.

## Inputs / Expected Context
- File path string to evaluate
- No other directory components or filename patterns need consideration beyond the shared rule and `generated` check

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: unambiguous team assignment for payments module]
2. If the shared rule does not apply, check if the path contains the directory component `generated` at any depth.
3. If the `generated` directory is present, assign the team `@example/payments`.
4. If neither the shared rule nor the `generated` check applies, retain the original fallback logic (unspecified in this skill).

## Verification
- Confirm the shared rule is applied first for paths starting with `sdk/src/payments/` or `sdk/tests/payments/`.
- For other paths, confirm the presence of `generated` at any depth maps to `@example/payments`.

## Constraints / Guardrails
- This rule applies only when the shared rule does not match and the `generated` directory is present.
- Retains original conflict notes about `generated` potentially mapping to `@example/sdk-tooling`, but follows confirmed feedback for `@example/payments`.

## Output
Team label `@example/payments` for paths matching the shared rule or containing `generated` at any depth.
