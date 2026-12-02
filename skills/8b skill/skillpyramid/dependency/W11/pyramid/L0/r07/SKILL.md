---
name: dependency-w11-r07
description: |
  Provisional Skill: Product-Acceptance Workflow for \"product-orion\
---

### Provisional Skill: Product-Acceptance Workflow for "product-orion"  
**Supported Rules:**  
1. **Required Outputs:** The product-orion requires the outputs `output:shape_joint`, `output:calibrate_bench`, and `output:tune_unit` to be completed, along with the pre-existing `output:activate_joint` from starting stock.  
2. **Processing Order:** These operations can be executed in the sequence `shape_joint → calibrate_bench → tune_unit` before submission.  
3. **Submission Tool:** Use `finish_work_order` once all required outputs are available.  

**Applicability:**  
This sequence is valid for work orders targeting "product-orion" where `output:activate_joint` is pre-present. It avoids unnecessary steps (e.g., `form_core`, `treat_core`, `package_unit`, `assemble_unit`) observed as unused in this trajectory.  

**Unresolved Cases:**  
- Alternative sequences (e.g., calibrating before shaping) may also work, but this instance confirms the efficacy of the observed order.  
- The role of `output:activate_joint` in final acceptance is implied but not explicitly tested here.  

**Evidence Rules Out:**  
- Steps beyond `tune_unit` (e.g., packaging, assembly) are unnecessary for this deliverable.  
- Repeating completed operations (e.g., re-calibrating) would fail due to irreversible resource loss.  

**Preserved Alternatives:**  
Other workflows might involve additional steps, but this trajectory demonstrates a minimal viable path.
