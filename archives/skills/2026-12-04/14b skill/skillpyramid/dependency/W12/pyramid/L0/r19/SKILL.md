---
name: dependency-w12-r19
description: |
  Provisional Skill: **Product-orion Assembly Workflow**
---

### Provisional Skill: **Product-orion Assembly Workflow**

**Established Rules from Observations:**  
- To produce a qualified `product-orion`, the workpiece must complete **all required processing steps** in the acceptance rule, including:  
  - `output:form_core` (already present in starting_stock)  
  - `output:treat_core` (already present in starting_stock)  
  - `output:activate_joint`  
  - `output:shape_joint`  
  - `output:calibrate_bench`  
  - `output:assemble_unit`  
  - **Additionally**, `output:tune_unit` and `output:package_unit` (not observed in this trajectory) are likely required, as the submission failed despite completing 4/5 new required outputs.  

- **Submission via `finish_work_order`** requires all outputs in the acceptance rule to be present. The failure at step 5 (`publication_rejected`) confirms that incomplete processing (missing at least one required output) blocks acceptance.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out**: Reusing incomplete outputs (e.g., skipping `tune_unit` or `package_unit`) does not satisfy the acceptance rule. The trajectory’s failure after 5 steps (with 4 new outputs completed) confirms that **all required outputs must be explicitly generated**.  
- **Untested**: Whether alternative sequences (e.g., reordering `calibrate_bench` or `shape_joint`) or partial reuse of starting_stock outputs could reduce calls while meeting acceptance rules. The current evidence does not confirm or refute this.  

**Preserved Alternatives**:  
- The acceptance rule for `product-orion` may require **all outputs** from `form_core` → `treat_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`. This trajectory missing `tune_unit` and `package_unit` explains the rejection.  
- The `deliver` tool (not used here) might accept a different subset of outputs, but this remains untested.  

**Actionable Insight**:  
Always verify **all acceptance-rule outputs** are present before submission. Missing steps like `tune_unit` or `package_unit` will permanently block acceptance, even if other steps are completed.
