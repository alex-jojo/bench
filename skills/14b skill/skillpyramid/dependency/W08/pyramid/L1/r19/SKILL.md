---
name: dependency-w08-r19
description: |
  Ensure all product acceptance rule outputs are completed before delivery
---

# Ensure Acceptance Rule Completion Before Delivery

## Purpose
Verify that all outputs required by the product's acceptance rule are explicitly completed and validated before invoking the `deliver` tool to prevent delivery rejection.

## When to Use
When the workpiece is nearing completion and the `deliver` tool is about to be used, but not all acceptance rule outputs are confirmed to be present in `available_outputs`.

## Inputs / Expected Context
- A workpiece with partial processing steps completed (e.g., `treat_core`, `form_core`, `assemble_unit`, `tune_unit`).
- `output:calibrate_bench` available via [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench].
- The `deliver` tool is about to be used but acceptance rule outputs are unverified.

## Workflow
1. [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
2. Execute `treat_core`, `form_core`, `assemble_unit`, and `tune_unit` as observed in the trajectory.
3. Use the `inspect` tool to confirm all required outputs (e.g., `output:package_unit` if needed) are present in `available_outputs`.
4. Only invoke `deliver` after all acceptance rule outputs are validated.

## Verification
- The `inspect` tool confirms all required outputs are in `available_outputs`.
- No `publication_rejected` error occurs when using `deliver`.

## Constraints / Guardrails
- Do not skip `inspect` before `deliver` to avoid missing ungenerated outputs.
- Avoid reusing incomplete or unverified outputs in acceptance rules.

## Output
- A successfully delivered product with all acceptance rule outputs explicitly completed and validated.
