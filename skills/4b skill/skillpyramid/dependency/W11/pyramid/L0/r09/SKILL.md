---
name: dependency-w11-r09
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the work order requires sequential processing of **form_core**, **assemble_unit**, **shape_joint**, **calibrate_bench**, **tune_unit**, and **package_unit**, followed by **deliver**. The starting stock provides **activated_joint** and **treated_core**, which are not processed (as they are pre-present). The deliver step is triggered only when all required outputs (**form_core**, **assemble_unit**, **shape_joint**, **calibrate_bench**, **tune_unit**, **package_unit**) are available, confirming that these are necessary for product qualification.  

**Observed Rules:**  
- **form_core** must precede **assemble_unit** (outputs are reused).  
- **shape_joint** depends on **activated_joint** (pre-existing).  
- **calibrate_bench** is performed independently but is required for the final delivery.  
- **tune_unit** and **package_unit** are executed in sequence, with **package_unit** being the final step before delivery.  

**Untested Possibility:**  
The necessity of **calibrate_bench** is untested. While the trajectory includes it, the starting stock does not mention a calibrated fixture, and its absence could theoretically allow alternative paths (e.g., skipping calibration if the core is already treated). However, the evidence rules out this possibility because the deliver step succeeded only after calibrate_bench was completed.  

**Alternative Explanations:**  
- **tune_unit** might be reordered relative to **package_unit**, but the trajectory’s success implies the current order is valid.  
- **shape_joint** could theoretically be delayed, but the observed sequence aligns with the required outputs for delivery.
