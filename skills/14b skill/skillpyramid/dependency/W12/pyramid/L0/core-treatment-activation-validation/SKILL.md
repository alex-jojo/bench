---
name: core-treatment-activation-validation
description: |
  Fundamental atomic operations for core treatment, joint activation, and prerequisite validation
---

# Core Treatment, Joint Activation, and Prerequisite Validation

## Purpose
Provide reusable atomic operations for core treatment (`treat_core`), joint activation (`activate_joint`), and validation of processing prerequisites as foundational steps for higher-level workflows.

## When to Use
When core treatment, joint activation, or prerequisite validation are required as standalone steps or prerequisites for assembly, calibration, or delivery workflows.

## Inputs / Expected Context
- Unprocessed workpiece with no prior outputs
- No conflicting resources or incomplete operations

## Workflow
[reuse skill: core-treatment-activation-validation | when: core treatment/joint activation required | provides: validated prerequisites and foundational outputs]
1. Execute `treat_core` to produce `output:treat_core` (core treatment)
2. Execute `activate_joint` to produce `output:activate_joint` (joint activation)
3. Validate processing prerequisites for subsequent operations (e.g., ensuring `treat_core` precedes `form_core`, `activate_joint` precedes `shape_joint`)

## Verification
- Confirm availability of `output:treat_core` and `output:activate_joint` post-processing
- Ensure no processing errors or workpiece scrapping during execution

## Constraints / Guardrails
- Processing is single-use; repeating operations after completion scraps the workpiece
- Prerequisite validation must occur before dependent operations (e.g., `form_core` requires `treat_core`, `shape_joint` requires `activate_joint`)

## Output
- `output:treat_core` (core treatment)
- `output:activate_joint` (joint activation)
- Verified prerequisite dependencies for downstream operations
