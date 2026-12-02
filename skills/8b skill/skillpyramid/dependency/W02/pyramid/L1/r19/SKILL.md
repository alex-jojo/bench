---
name: dependency-w02-r19
description: |
  Ensures core and joint preparation for Product-Nova using sequential prerequisite validation
---

### Core and Joint Preparation for Product-Nova

## Purpose
Prepares core and joint components for Product-Nova by enforcing sequential processing with explicit input-output dependencies through a reusable validation framework.

## When to Use
For Product-Nova assembly workflows requiring core treatment, core forming, joint shaping, and calibration to be executed in dependency order with pre-supplied activation joints.

## Inputs / Expected Context
- Pre-supplied `activate_joint` output from starting stock
- Acceptance rule requiring `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, and `assemble_unit` outputs
- Access to inspection tools for verifying intermediate results

## Workflow
[reuse skill: sequential-prerequisite-validation | when: "core preparation workflow" | provides: "dependency order enforcement"]
1. Validate starting stock contains `activate_joint` and required acceptance rule outputs
2. Execute core treatment (`treat_core`) → core forming (`form_core`) → joint shaping (`shape_joint`) → calibration (`calibrate_bench`) → assembly (`assemble_unit`) in sequence
3. Use inspection to confirm prerequisite completion and available_outputs after each operation
4. Ensure all required outputs are completed before submission

## Verification
- Confirm `activate_joint` is pre-supplied and not reprocessed
- Validate sequential execution of core/joint preparation steps
- Ensure all acceptance rule outputs are present in available_outputs
- Confirm submission tool aligns with product acceptance criteria

## Constraints / Guardrails
- **Strict Order Enforcement**: Core treatment must precede core forming, etc.
- **No Parallel Execution**: Dependent operations must execute sequentially
- **Premature Submission**: Submitting without complete outputs results in rejection
- **Dynamic Dependencies**: Acceptance rules may require additional outputs beyond the sequence

## Output
A validated sequence of processed outputs meeting Product-Nova's acceptance criteria, ready for submission
