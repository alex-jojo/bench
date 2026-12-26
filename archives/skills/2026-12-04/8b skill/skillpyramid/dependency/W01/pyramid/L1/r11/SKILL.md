---
name: dependency-w01-r11
description: |
  Execute form_core output using direct-single-output-processing when prerequisites are satisfied
---

### Core Formation Prerequisites with Direct Processing  
**Purpose**  
Trigger direct-single-output-processing to produce `form_core` when prerequisites are already met.

**When to Use**  
- Target requires `form_core` output  
- `activated_joint` (starting stock) and `calibrated_fixture` (from `calibrate_bench`) are available  
- No additional prerequisites are needed for `form_core`  

**Inputs / Expected Context**  
- `activated_joint` from starting stock  
- `calibrated_fixture` produced by `calibrate_bench`  
- No other prerequisites for `form_core`  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: form_core required | provides: direct processing]  
2. Confirm `output:form_core` appears in `available_outputs`  
3. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `output:form_core` appears in `available_outputs`  
- Ensure no prerequisites were missing (as per acceptance rules)  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable when `activated_joint` and `calibrated_fixture` are present  
- Fails if prerequisites are missing or multiple outputs are required  
- Does not handle sequential workflows or dependencies  

**Output**  
- `output:form_core` produced by the dedicated tool
