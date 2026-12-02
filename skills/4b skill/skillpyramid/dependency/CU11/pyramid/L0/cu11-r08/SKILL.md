---
name: dependency-cu11-cu11-r08
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that installing a component already present on the work image (e.g., `export_ready`) voids the work order, even if the required output (`layout_ready`) was previously installed. This rule applies when an installation attempt is made on a component that is already ready, regardless of the target output.  

**Observed Conditions:**  
- `layout_ready` was successfully installed (step 4), fulfilling the required output.  
- The final step attempted to install `export_ready`, which was already present (from step 6), causing the work order to end with a `candidate_void` error.  
- The task failed due to a prerequisite violation (installing a pre-existing component), not because the required output was unmet.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Whether `export_ready` is a prerequisite for `layout_ready` (unconfirmed by the trajectory).  
- **Evidence-Ruled-Out:** `export_ready` is not a prerequisite for `layout_ready`, as the task succeeded in installing `layout_ready` independently. The failure was due to the invalid `install_export` action, not a dependency chain.  

**Alternative Explanations:**  
- The work order might have been designed to require `export_ready` as a prerequisite, but this is not stated in the common instructions or trajectory.  
- The `candidate_void` error could indicate a system rule against re-installing pre-existing components, regardless of the target output.  

**Key Rule:**  
Installing a component that is already ready voids the work order, even if the required output is already fulfilled. This overrides the goal of completing the task when the required output is achieved.
