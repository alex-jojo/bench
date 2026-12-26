---
name: dependency-w09-r08
description: |
  Provisional Skill: **Product Delivery Workflow**
---

### Provisional Skill: **Product Delivery Workflow**

**Established Rules from Observations:**  
- To deliver a qualified product, the sequence **activate_joint → shape_joint → calibrate_bench → tune_unit → package_unit** must be completed, followed by **deliver**, assuming the starting_stock includes `output:form_core`, `output:assemble_unit`, and `output:treat_core`.  
- The `deliver` tool succeeds only when all required outputs (including those from starting_stock and completed steps) are present in `available_outputs`.  
- The `inspect` tool confirms available outputs and completed operations, enabling inference of prerequisites from starting_stock and executed steps.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Alternative sequences (e.g., reordering `calibrate_bench` or `tune_unit`) or skipping steps if starting_stock provided redundant outputs (e.g., `output:calibrate_bench` already present).  
- **Ruled Out:** Repeating completed operations (e.g., re-running `activate_joint`) or submitting before all required outputs are available (e.g., delivering without `output:package_unit`).  

**Unresolved Cases:**  
- Whether `output:form_core` and `output:treat_core` in starting_stock are prerequisites for other steps (e.g., `assemble_unit`).  
- Whether `output:calibrate_bench` is strictly required for `tune_unit` or `package_unit` (not tested here).  

**Preserved Alternatives:**  
- Independent operations (e.g., `inspect` at any step) may be interleaved.  
- Starting_stock may vary, potentially reducing required steps (e.g., if `output:assemble_unit` were missing, it would need to be generated).  

This skill reflects the observed workflow but avoids overgeneralizing beyond the single example.
