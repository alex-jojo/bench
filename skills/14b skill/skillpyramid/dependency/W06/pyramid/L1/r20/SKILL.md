---
name: dependency-w06-r20
description: |
  Provisional Skill: **Delivery Requirements for Qualified Product**
---

### Provisional Skill: **Delivery Requirements for Qualified Product**

**Established Observations:**  
- The delivery attempt (`deliver`) failed despite completing `treat_core`, `assemble_unit`, `calibrate_bench`, and `tune_unit`, suggesting these steps alone are insufficient for delivery acceptance.  
- The starting stock included `output:shape_joint` and `output:activate_joint`, but the acceptance rules likely require additional outputs or specific processing order.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The sequence of steps taken (treat_core → [reuse skill: form-core-output | when: needed | provides: output:form_core] → assemble_unit → calibrate_bench → tune_unit) is **not sufficient** for delivery acceptance.  
- **Untested:** Whether `package_unit` or other unexecuted tools (e.g., `finish_work_order`) are required, or if dependencies (e.g., `calibrate_bench` must precede `assemble_unit`) were violated.  

**Alternative Explanations Preserved:**  
- The delivery acceptance rule may require **all** outputs from [reuse skill: form-core-output | when: needed | provides: output:form_core], `treat_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`.  
- The failure could stem from missing prerequisites (e.g., `calibrate_bench` not being completed before `assemble_unit`), though the order here was independent.  

**Applicability:**  
This skill applies to future delivery tasks in the same instance, emphasizing the need to verify full compliance with delivery acceptance rules beyond partial processing. A single example cannot confirm universal rules, so further testing is required.

## Workflow
1. Execute `treat_core` to generate treated core output.  
2. [reuse skill: form-core-output | when: needed | provides: output:form_core] to ensure `output:form_core` is available.  
3. Execute `assemble_unit` to produce assembly-station output.  
4. Run `calibrate_bench` to generate calibrated fixture output.  
5. Perform `tune_unit` to finalize tuning-station output.  
6. Verify all required outputs are present via inspection before attempting delivery.  

## Inputs / Expected Context
- Starting stock with `output:shape_joint` and `output:activate_joint`  
- `output:form_core` generated via [reuse skill: form-core-output | when: needed | provides: output:form_core]  
- Sufficient work units for all required operations
