---
name: sequential-processing-product-luma
description: |
  Execute sequential tools for product-luma assembly using direct tool execution
---

### Skill: Sequential Processing for Product-Luma Assembly with Direct Tool Execution  
**Supported Rules**:  
- **Core Preparation**: `shape_joint`, `treat_core`, and `form_core` must precede `assemble_unit`.  
- **Assembly Dependency**: `assemble_unit` requires outputs from `shape_joint`, `treat_core`, and `form_core`.  
- **Submission**: `finish_work_order` is valid after assembling the unit, provided all required outputs are available.  

**Observations**:  
- The trajectory confirms that the sequence `shape_joint`, `treat_core`, `form_core`, `assemble_unit`, and `finish_work_order` completes the product-luma without failures.  
- The starting stock included `output:activate_joint`, which was not used in the steps, suggesting it may be optional or part of a different pathway.  

**Unresolved Cases**:  
- **Alternative Order**: Could `calibrate_bench` or `tune_unit` be inserted before `form_core`? The evidence does not rule this out, as the trajectory does not include such steps.  
- **Redundancy**: The presence of `activate_joint` in starting stock without usage implies it may not be strictly required for this specific product-luma target.  

**Applicability**:  
This sequence is valid for product-luma when `activate_joint` is pre-existing. Other configurations may require additional steps or adjustments.

## Workflow
1. [reuse skill: direct-tool-execution | when: shape_joint | provides: shape_joint]  
2. [reuse skill: direct-tool-execution | when: treat_core | provides: treat_core]  
3. [reuse skill: direct-tool-execution | when: form_core | provides: form_core]  
4. [reuse skill: direct-tool-execution | when: assemble_unit | provides: assemble_unit]  
5. Submit using `finish_work_order` once all required outputs are available.

## Verification
Confirm the outputs `output:shape_joint`, `output:treat_core`, `output:form_core`, and `output:assemble_unit` are available in `available_outputs` before submitting with `finish_work_order`.

## Constraints / Guardrails
- Each tool execution must be completed in sequence.  
- Direct tool execution assumes no prerequisites (as defined by `direct-tool-execution`).  
- `finish_work_order` requires all prior outputs to be available.  
- `activate_joint` in starting stock is optional and not used in this workflow.
