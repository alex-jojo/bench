---
name: dependency-w10-r04
description: |
  Provisional Skill: Shaped Joint Production
---

### Provisional Skill: Shaped Joint Production

**Supported Rule:**  
When the target is to produce `output:shape_joint` and the starting stock includes `output:activate_joint`, the required action is to execute the `shape_joint` tool. This is confirmed by the trajectory where `shape_joint` was directly applied to the pre-existing `output:activate_joint`, resulting in successful completion of the target output.

**Applicability:**  
- **Inputs:** Requires `output:activate_joint` (already present in starting stock).  
- **Processing:** Directly applies `shape_joint` to produce `output:shape_joint`.  
- **Submission:** Uses `finish_work_order` to confirm the target is met.  

**Unresolved Cases:**  
- **Untested Possibilities:** The trajectory does not rule out scenarios where additional steps (e.g., `calibrate_bench`, `treat_core`) might be required if the starting stock lacked `output:activate_joint` or if the acceptance rule demanded further processing.  
- **Evidence-Ruled-Out Cases:** The trajectory confirms that steps like `calibrate_bench` or `tune_unit` were unnecessary here, as the target was achieved without them. However, this does not generalize to all cases (e.g., if the target required a calibrated fixture or treated core).  

**Alternative Explanations Preserved:**  
- The trajectory does not exclude the possibility of alternative sequences (e.g., reordering operations) or dependencies not observed here. For example, if `output:activate_joint` had required prior calibration, this case would not have demonstrated that.  

**Observations from Trajectory:**  
- `output:activate_joint` was preloaded in starting stock.  
- `shape_joint` was executed once and succeeded, adding `output:shape_joint` to available outputs.  
- No other tools were required to meet the target.
