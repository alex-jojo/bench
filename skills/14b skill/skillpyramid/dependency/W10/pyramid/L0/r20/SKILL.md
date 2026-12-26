---
name: dependency-w10-r20
description: |
  Provisional Skill: Packaging as a Delivery Prerequisite
---

### Provisional Skill: Packaging as a Delivery Prerequisite

**Observed Conditions:**  
The trajectory completed `treat_core`, `form_core`, `assemble_unit`, `calibrate_bench`, and `tune_unit`, then attempted delivery. The submission failed (`publication_rejected`), indicating incomplete acceptance criteria despite producing 5 of 6 required outputs (per `new_required_outputs_total`). The missing output is likely `package_unit`, as it was never executed.

**Supported Rules:**  
- Delivery requires all outputs in its acceptance rule. The failure implies `package_unit` (or another unexecuted step) was missing.  
- Processing steps are single-use; reusing completed operations is invalid.  

**Untested Possibility:**  
The acceptance rule might require `package_unit` output, which was not completed in this trajectory.  

**Evidence-Ruled-Out Possibility:**  
The sequence `treat_core → form_core → assemble_unit → calibrate_bench → tune_unit → deliver` alone is insufficient for delivery acceptance.  

**Alternative Explanations Preserved:**  
- The acceptance rule might require inspection (`inspect`) to confirm outputs before delivery.  
- `package_unit` might depend on prior steps (e.g., `assemble_unit` output), but this dependency was not explicitly tested.  

**Applicability:**  
Future tasks must include `package_unit` before delivery unless evidence confirms it is unnecessary.
