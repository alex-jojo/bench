---
name: dependency-w02-r09
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the product-nova requires sequential processing of `activate_joint`, `calibrate_bench`, `form_core`, `shape_joint`, `assemble_unit`, and `tune_unit`, starting with the pre-existing `treat_core`. These steps collectively produce all required outputs for submission via `finish_work_order`.  

**Observed Rules:**  
- **Necessary Inputs:** `treat_core` (starting stock) is a prerequisite for all subsequent steps.  
- **Order Dependency:** Steps must follow the sequence from `activate_joint` to `tune_unit` to accumulate required outputs.  
- **Acceptance Criteria:** All six outputs (`activate_joint`, `calibrate_bench`, `form_core`, `shape_joint`, `assemble_unit`, `tune_unit`) must be present for successful submission.  

**Untested Possibility:**  
Reordering independent operations (e.g., `calibrate_bench` before `form_core`) could theoretically yield the same result, but the trajectory does not test this. The success of the observed sequence does not rule out alternative orders.  

**Evidence-Ruled-Out Cases:**  
- Missing any step (e.g., skipping `form_core`) would fail to meet acceptance rules.  
- Reusing completed operations (e.g., re-running `activate_joint`) is invalid and scraps the workpiece.  

**Unresolved Cases:**  
- Whether `treat_core` can be substituted with another input (not tested).  
- Whether parallel processing (e.g., `calibrate_bench` and `form_core` simultaneously) is permitted (not observed).
