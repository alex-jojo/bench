---
name: dependency-w08-r07
description: |
  Provisional Skill: **Product-Nova Assembly Sequence**
---

### Provisional Skill: **Product-Nova Assembly Sequence**

**Established Rules from Observations:**  
- When the starting stock includes **activated joint**, **formed core**, and **treated core**, the successful production of **product-nova** requires completing the following processing steps:  
  1. **`shape_joint`** (to generate shaped joint output)  
  2. **`assemble_unit`** (to generate assembly-station output)  
  3. [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]  
  4. **`tune_unit`** (to generate tuning-station output)  
- These steps, combined with the starting stock, satisfy the product-nova acceptance rule.  

**Applicability:**  
- The sequence assumes **independent operations** (as per public instructions) may be reordered, but all four steps are **required** in this instance.  
- The **`finish_work_order`** submission tool confirms completion when all outputs are present.  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  - Whether **`calibrate_bench`** or **`tune_unit`** are strictly necessary (e.g., could the product-nova accept outputs without them?).  
  - Whether alternative sequences (e.g., `tune_unit` before `assemble_unit`) would also succeed.  
- **Ruled Out by Evidence:**  
  - Repeating completed operations (e.g., re-running `shape_joint`) would scrap the workpiece, as observed in the "processing is single-use" rule.  
  - Submitting without all four steps (e.g., skipping the calibrated fixture output) would fail, as the terminal outcome only succeeded after all steps were completed.  

**Preserved Alternatives:**  
- The acceptance rule for product-nova may vary across instances (e.g., different required outputs).  
- Starting stock variations (e.g., missing `treated_core`) could alter required steps.  

This skill reflects the observed dependencies but avoids overgeneralizing beyond this single example.
