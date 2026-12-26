---
name: dependency-w07-r06
description: |
  Provisional Skill: Calibrated Fixture Production Workflow with Direct Tool Execution
---

### Provisional Skill: Calibrated Fixture Production Workflow with Direct Tool Execution  
**Supported Rules:**  
- **Dependency Chain:** To produce `output:calibrate_bench`, execute `shape_joint`, `assemble_unit`, and `calibrate_bench` in sequence using direct tool execution when prerequisites are met.  
- **Submission Rule:** After completing all required processing, call `finish_work_order` with the target `output:calibrate_bench` to finalize the work order.  
- **Starting Stock Utilization:** Pre-existing outputs (`output:activate_joint`, `output:form_core`, `output:treat_core`) in the starting stock satisfy prerequisites for `assemble_unit`, eliminating the need to reprocess them.  

**Applicability:**  
This sequence is valid for work orders targeting the calibrated fixture output (`output:calibrate_bench`) when the starting stock includes `output:activate_joint`, `output:form_core`, and `output:treat_core`.  

**Unresolved Cases:**  
- **Alternative Order:** The evidence does not rule out executing `assemble_unit` before `shape_joint` if dependencies allow (e.g., if `assemble_unit` requires `output:shape_joint` as an input).  
- **Parallel Processing:** Independent operations like `tune_unit` or `package_unit` could theoretically be interleaved if not required by the target’s acceptance rule.  

**Ruled Out Possibilities:**  
- Repeating a completed operation (e.g., re-running `calibrate_bench`) would permanently scrap the workpiece, as confirmed by the terminal outcome.  
- Omitting `assemble_unit` would fail to meet the target’s acceptance rule, as the trajectory’s success depends on its inclusion.  

**Note:** This example demonstrates a valid path but does not establish universal rules. Other configurations or dependencies may require adjustments.

## Workflow
1. [reuse skill: direct-tool-execution | when: shape_joint prerequisites are met | provides: shaped joint]  
2. [reuse skill: direct-tool-execution | when: assemble_unit prerequisites are met | provides: assembled unit]  
3. [reuse skill: direct-tool-execution | when: calibrate_bench prerequisites are met | provides: calibrated fixture]  

## Verification
Check that `output:calibrate_bench` appears in `available_outputs` after executing all steps. Confirm the operations `shape_joint`, `assemble_unit`, and `calibrate_bench` are recorded in `episode_completed_operations`.

## Constraints / Guardrails
- Processing is single-use; repeating a completed operation scraps the workpiece.  
- Requires explicit confirmation that prerequisites are met (e.g., via `inspect`).  
- Direct tool execution assumes all prerequisites are already satisfied in `available_outputs`.
