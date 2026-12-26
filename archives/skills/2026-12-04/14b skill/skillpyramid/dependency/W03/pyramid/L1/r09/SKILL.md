---
name: dependency-w03-r09
description: |
  Product-Luma Assembly Workflow with Prerequisite Validation
---

# Product-Luma Assembly Workflow with Prerequisite Validation

## Purpose
Assemble a qualified `product-luma` by validating prerequisites for each processing step and executing the required operations in sequence

## When to Use
When assembling a `product-luma` requiring joint shaping, core treatment, core forming, unit assembly, and final submission with automated prerequisite validation

## Inputs / Expected Context
- Starting_stock containing initial workpiece and tools
- Available_outputs from prior operations
- Episode-completed operations history
- Processing tools: `shape_joint`, `treat_core`, `form_core`, `assemble_unit`, `finish_work_order`

## Workflow
1. [reuse skill: prerequisite-validation-for-processing-steps | when: before joint shaping | provides: confirms shaped joint dependencies]
2. Execute `shape_joint` to generate shaped joint output
3. [reuse skill: prerequisite-validation-for-processing-steps | when: before core treatment | provides: confirms treated core dependencies]
4. Execute `treat_core` to produce treated core output
5. [reuse skill: prerequisite-validation-for-processing-steps | when: before core forming | provides: confirms formed core dependencies]
6. Execute `form_core` to create formed core output
7. [reuse skill: prerequisite-validation-for-processing-steps | when: before unit assembly | provides: confirms assembly dependencies]
8. Execute `assemble_unit` to generate assembly-station output
9. [reuse skill: prerequisite-validation-for-processing-steps | when: before product submission | provides: confirms all product-luma dependencies]
10. Submit via `finish_work_order` when all required outputs are validated

## Verification
Confirm all processing steps executed successfully with prerequisite validation passing for each step, and `finish_work_order` submission accepted

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- All dependencies must be explicitly validated before execution
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding

## Output
Validated `product-luma` with all required outputs (shaped joint, treated core, formed core, assembly-station output) and successful submission via `finish_work_order`
