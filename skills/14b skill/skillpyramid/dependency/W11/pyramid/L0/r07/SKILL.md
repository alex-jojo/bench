---
name: dependency-w11-r07
description: |
  Provisional Skill: **Product-orion Assembly Workflow**
---

### Provisional Skill: **Product-orion Assembly Workflow**

**Established Rules from Observations:**  
1. **Required Outputs for Product-orion:**  
   - `output:shape_joint` (joint-shaping station)  
   - `output:calibrate_bench` (fixture calibration)  
   - `output:tune_unit` (tuning station)  
   These three outputs were completed in sequence and submitted via `finish_work_order` to achieve successful product acceptance.  

2. **Submission Logic:**  
   - The `finish_work_order` tool is valid for product-orion targets when all required outputs are present.  
   - No intermediate inspection was needed; submission succeeded directly after completing the three steps.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:**  
  - Whether alternative sequences (e.g., `calibrate_bench` before `shape_joint`) or additional steps (e.g., `form_core`, `treat_core`) could also satisfy the product-orion acceptance rule.  
  - Whether partial reuse of starting_stock (e.g., skipping `shape_joint` if `output:activate_joint` sufficed) would work.  

- **Ruled Out:**  
  - Repeating a completed operation (e.g., re-running `shape_joint`) would not be valid, as it would scrap the workpiece (per common_instructions).  
  - Submitting before completing all three required outputs (`shape_joint`, `calibrate_bench`, `tune_unit`) is invalid, as the terminal outcome only succeeded after all were completed.  

**Preserved Alternatives:**  
- The acceptance rule for product-orion might require exactly these three outputs, but the instance does not confirm whether they are minimal or if other combinations (e.g., `assemble_unit` + `package_unit`) could also work.  
- The role of `output:activate_joint` in starting_stock remains untested as a potential substitute for `output:shape_joint`.  

**Applicability:**  
This skill applies to product-orion targets in this instance but cannot generalize to other product types or delivery orders without further evidence.
