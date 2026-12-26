---
name: CO-co07-h18
description: |
  **Skill Induction with Payments Team Check:**
---

**Skill Induction:**

- **Observation**: The path `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` contains `generated` (fact c) and ends with `.py` (fact f), but the label `@example/sdk-tooling` was incorrectly submitted.  
- **Inference**: The presence of `generated` and `.py` does **not** reliably map to `@example/sdk-tooling` in this case. Instead, the correct label likely depends on deeper context (e.g., the file’s role in code generation workflows or its relation to `orders`/`v1`).  
- **Untested Possibility**: Files under `generated` might belong to `@example/core` if they are auto-generated infrastructure code, not tooling.  
- **Evidence Rules Out**: The assumption that `generated + .py` always maps to `@example/sdk-tooling` is invalid.  

**Provisional Skill:**  
If a file is in `sdk/src` and contains `generated` in its path (fact c), default to `@example/core` unless explicitly tied to tooling logic (e.g., `sdk/tooling/` or `sdk/tests/`).  

**Unresolved Alternative:**  
Files in `generated` might still belong to `@example/sdk-tooling` if they directly support SDK generation workflows (e.g., `codegen/` or `schema/` subdirectories). Further examples are needed to distinguish these cases.  

**Instance-Specific Guidance:**  
For paths in `sdk/src` with `generated` and `.py`, prioritize `@example/core` unless the file is explicitly part of SDK generation tooling (e.g., `sdk/tooling/`).  

**New Rule Integration:**  
Before evaluating other conditions, check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/` using the shared team assignment rule.

# SDK Path to Core/Tooling Team Mapping with Payments Check

## Purpose
Determine the owning team for files in the `generated` directory under `sdk/src/` paths, with an override for `payments` module paths.

## When to Use
When evaluating file ownership for paths in `sdk/src` that contain `generated` or `.py`, but not in the `payments` module.

## Inputs / Expected Context
- File path string to evaluate
- Contextual knowledge of whether the path starts with `sdk/src/payments/` or `sdk/tests/payments/`

## Workflow
1. [reuse skill: sdk-path-to-payments-team | when: path starts with payments | provides: team assignment]
2. If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign the team `@example/payments` unconditionally
3. If not, check if the path is in `sdk/src` and contains `generated` in its path (fact c)
4. If true, default to `@example/core` unless the file is explicitly part of SDK generation tooling (e.g., `sdk/tooling/` or `sdk/tests/`)
5. The presence of `.py` files in `generated` directories does not override this rule unless explicitly tied to tooling logic

## Verification
Confirm the path does not start with `sdk/src/payments/` or `sdk/tests/payments/`, and that the `generated` directory check is applied correctly with the `@example/core` default unless tooling-specific.

## Constraints / Guardrails
- This rule applies only when `payments` is not the immediate directory after `sdk/src/` or `sdk/tests/`
- Overrides other potential team assignments for non-payments paths with `generated` directories
- Does not consider `.py` files as a standalone indicator for team assignment

## Output
Team label `@example/core` for qualifying paths, with `@example/payments` applied if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
