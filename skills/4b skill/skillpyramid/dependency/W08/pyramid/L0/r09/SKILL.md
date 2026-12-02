---
name: dependency-w08-r09
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The work order requires producing a qualified product by completing the sequence of operations: `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`, using the pre-supplied `output:activate_joint` and `output:treat_core` as inputs. The delivery step (`deliver`) is triggered when all required outputs are available, confirming the product meets acceptance criteria.  

**Observed Rules:**  
- **Dependency Chain:** `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` must be executed in order to generate all required outputs.  
- **Acceptance Rule:** The product is qualified only when all outputs from the sequence (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) and pre-supplied inputs (`activate_joint`, `treat_core`) are present.  

**Untested Possibility:**  
Could `calibrate_bench` be omitted if the core is already treated? The evidence does not rule this out, as the acceptance rule explicitly requires `calibrate_bench` regardless of pre-existing inputs.  

**Ruled-Out Explanation:**  
Skipping `form_core` or `shape_joint` would fail the acceptance rule, as these outputs are mandatory for the product’s qualification. The trajectory confirms these steps are necessary.  

**Alternative Explanation:**  
The order of operations (e.g., `assemble_unit` before `calibrate_bench`) is legally independent but observed in this case. The rules permit reordering, but the trajectory’s success depends on the specific sequence provided.
