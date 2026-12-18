---
name: dependency-w11-r19
description: |
  Provisional Skill: **Delivery Requires Full Acceptance Rule Outputs**
---

### Provisional Skill: **Delivery Requires Full Acceptance Rule Outputs**

**Supported Rules:**  
- **Delivery acceptance** requires **all outputs in the target rule** (e.g., `delivered`).  
- **Missing steps** (e.g., `package_unit`) invalidate submission, even if other outputs are present.  
- **Inspection** (`inspect`) may be implicitly required before submission, but is not explicitly enforced in this instance.  

**Observations Establish:**  
- The trajectory completed **5/6 required outputs** (`treat_core`, `form_core`, `calibrate_bench`, `tune_unit`, `assemble_unit`) but **omitted `package_unit`**.  
- The `deliver` step failed with `publication_rejected`, correlating with the absence of `package_unit` in `available_outputs`.  
- No `inspect` tool use occurred, leaving unresolved whether inspection is a prerequisite for delivery.  

**Ruled Out:**  
- The failure is **not due to missing joints** (`activate_joint`/`shape_joint` were in starting stock).  
- The failure is **not due to resource exhaustion** (work units dropped from 24 to 19, leaving 19 remaining).  

**Untested Possibilities:**  
- **Unpackaged product** (`package_unit` missing) directly caused rejection.  
- **Implicit inspection** step was skipped, potentially invalidating the product.  

**Alternative Explanations:**  
- The `deliver` tool might require explicit `inspect` prior to submission, but this is not enforced in the observed steps.  
- The `package_unit` step could be optional in some configurations, but the terminal outcome rules this out for this instance.  

**Applicability:**  
This skill applies to product delivery orders requiring **all outputs in the acceptance rule**. It does not establish a universal rule but highlights the observed dependency on `package_unit` in this case.
