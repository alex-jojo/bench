---
name: dependency-w10-r05
description: |
  Provisional Skill: Product-Luma Assembly Workflow with Prerequisite Reuse
---

### Provisional Skill: Product-Luma Assembly Workflow

**Established Rules:**
- **Required Processing:** To produce a qualified `product-luma`, the workpiece must use the `core-formation-and-assembly-prerequisites` skill to ensure foundational `output:form_core` and `output:assemble_unit` are available. These outputs were confirmed via inspection as required for acceptance.
- **Submission Condition:** The `finish_work_order` tool successfully submits the product after prerequisite completion, verifying downstream workflows depend on these foundational outputs.

**Evidence-Ruled-Out Possibilities:**
- **Unnecessary Steps:** The trajectory did not require `calibrate_bench`, `shape_joint`, `package_unit`, or `tune_unit` for this product. Their absence in the successful workflow suggests they are not mandatory for `product-luma` in this instance.

**Untested Alternatives:**
- **Dependency Order:** While `form_core` precedes `assemble_unit` in the shared prerequisite, alternative sequences remain untested.
- **Redundant Processing:** The starting stock included `output:treat_core`, but `form_core` was still required, confirming its independence from `treat_core`.

**Constraints:**
- A single example cannot confirm universal dependencies. Further validation is needed to rule out alternative paths or confirm irrelevance of untested tools.

## When to Use
When assembling `product-luma` and requiring foundational `output:form_core` and `output:assemble_unit` as prerequisites, regardless of higher-level product-specific logic.

## Inputs / Expected Context
- Starting stock must not already include `output:form_core` or `output:assemble_unit`
- No prior processing of these outputs in the current work order

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: foundational core/assembly required | provides: `output:form_core`, `output:assemble_unit`]
2. Confirm `output:form_core` and `output:assemble_unit` are available via inspection
3. Submit product using `finish_work_order` tool

## Verification
- Confirm both `output:form_core` and `output:assemble_unit` are present in `available_outputs` after prerequisite execution
- Ensure no work-unit exhaustion or irreversible failures occurred during processing

## Constraints / Guardrails
- Cannot be skipped or reordered within this workflow
- Only applicable when these outputs are explicitly required by downstream workflows

## Output
- `product-luma` (qualified product assembly)
