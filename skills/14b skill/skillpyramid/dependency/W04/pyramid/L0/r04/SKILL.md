---
name: dependency-w04-r04
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Activate joint and shape joint when form_core and treat_core are already present to produce a qualified product-solis.**  

#### Observations:  
- The starting stock included **form_core** and **treat_core**, which were prerequisites for the target.  
- Processing **activate_joint** and **shape_joint** (both not in starting_stock) completed the required outputs for submission via **finish_work_order**.  
- Inspection confirmed **activate_joint** and **shape_joint** were available after processing, alongside the pre-existing **form_core** and **treat_core**.  

#### Applicability:  
- This sequence satisfies the acceptance rule for **product-solis** in this instance, assuming the target requires all four outputs (**form_core**, **treat_core**, **activate_joint**, **shape_joint**).  
- **Independent operations** (e.g., calibrate_bench, tune_unit) were not required here but may be needed in other scenarios.  

#### Unresolved Cases:  
- **Untested possibilities**: Whether other tools (e.g., assemble_unit, package_unit) are optional or required for **product-solis** in different configurations.  
- **Evidence rules out**: No need for **calibrate_bench** or **tune_unit** in this specific case, as their absence did not prevent successful submission.  

#### Notes:  
- A single example does not confirm universal dependencies. Alternative paths (e.g., reusing **treat_core** with different processing) remain plausible.  
- Repeating **activate_joint** or **shape_joint** would scrap the workpiece, as processing is single-use.
