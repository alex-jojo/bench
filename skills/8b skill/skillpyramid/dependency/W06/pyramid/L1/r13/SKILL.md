---
name: dependency-w06-r13
description: |
  Provisional Skill: Assembly-Station Output Production with Joint Shaping Reuse
---

### Provisional Skill: Assembly-Station Output Production with Joint Shaping Reuse  
**Supported Rules:**  
- **Required Outputs for `assemble_unit`:** The `assemble_unit` tool requires the **shaped joint** (produced via `shape-joint`) and **activated joint** (available in starting stock) as inputs. A calibrated fixture (`output:calibrate_bench`) must also be present before `assemble_unit` can proceed.  
- **Dependency Order:** `shape-joint` must be executed **before** `calibrate_bench` and `assemble_unit`, as these outputs are prerequisites for the workflow.  

**Workflow:**  
1. [reuse skill: reuse-shape-joint | when: `output:activate_joint` is available | provides: `output:shape_joint`]  
2. Execute `calibrate_bench` to produce `output:calibrate_bench`.  
3. Execute `assemble_unit` with `shaped_joint`, `activated_joint` (from starting stock), and `calibrate_bench` as inputs.  

**Verification:**  
- Confirm `output:shape_joint` is available after step 1.  
- Confirm `output:calibrate_bench` is available after step 2.  
- Confirm `output:assemble_unit` is available after step 3.  

**Constraints / Guardrails:**  
- This operation is single-use; repeating it after success will scrap the workpiece.  
- Requires `output:activate_joint` to be present in starting_stock.  
- `reuse-shape-joint` must complete successfully before proceeding to `calibrate_bench`.
