---
name: dependency-w01-r02
description: |
  Provisional Skill: Formed Core Production via Treated Core Input
---

### Provisional Skill: Formed Core Production via Treated Core Input

**Supported Rules:**  
1. **Dependency Rule:** If `output:treat_core` is present in starting_stock or available_outputs, the `form_core` tool can be applied directly to produce `output:form_core`.  
2. **Submission Rule:** Once `output:form_core` is generated, the `finish_work_order` tool is required to submit the deliverable, as the target explicitly requires the formed core output.  
3. **Inspection Rule:** An initial `inspect` step is necessary to confirm the presence of `output:treat_core` and verify the absence of prerequisites for `form_core`.  

**Applicability:**  
This skill applies to work orders where the starting_stock includes `output:treat_core` and the target is to produce `output:form_core`. It assumes no additional processing steps (e.g., calibration, shaping, or assembly) are required for the deliverable.  

**Unresolved Cases:**  
- **Alternative Path:** If `output:treat_core` were absent, the trajectory might require prior steps (e.g., `treat_core` processing). However, the evidence here rules out such dependencies for this instance.  
- **Untested Possibility:** The use of `deliver` instead of `finish_work_order` could be viable for product orders, but this instance explicitly uses `finish_work_order` for a local target, so its applicability to delivery orders remains unconfirmed.  

**Observations:**  
- The initial `inspect` confirmed `output:treat_core` was present, enabling direct use of `form_core`.  
- The successful submission via `finish_work_order` validated that the formed core met the target criteria.  
- No intermediate steps (e.g., calibration, assembly) were required, as the trajectory completed in 2 calls (despite 4 total steps due to inspections).  

**Caveats:**  
This skill is provisional and applies only to cases where `output:treat_core` is preexisting. It does not generalize to scenarios requiring additional processing or different submission tools.
