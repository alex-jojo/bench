---
name: dependency-w04-r13
description: |
  Provisional Skill: Shaped Joint Production Prerequisites
---

### Provisional Skill: Shaped Joint Production Prerequisites

**Observed Rule:**  
To produce the `output:shape_joint`, the `activate_joint` operation must be completed before attempting `shape_joint`. This is inferred from the terminal failure when `shape_joint` was executed without prior activation, which caused irreversible scrapping due to a missing prerequisite.

**Applicability:**  
The trajectory shows that `shape_joint` was attempted after `treat_core`, `calibrate_bench`, `tune_unit`, and `form_core`, but **not** after `activate_joint`. The system’s feedback explicitly identifies the failure as `missing_processing_prerequisite`, confirming that `activate_joint` was required but unexecuted.

**Unresolved Cases:**  
- Alternative sequences (e.g., `activate_joint` → `shape_joint` → other steps) are untested but plausible.  
- The exact input dependencies of `shape_joint` are not fully specified in the tool descriptions, leaving room for other prerequisites (e.g., `calibrate_bench` or `form_core` outputs).  

**Evidence-Ruled-Out Possibility:**  
The current sequence (e.g., `treat_core` → `calibrate_bench` → `form_core` → `shape_joint`) is invalid without `activate_joint`, as confirmed by the irreversible failure.  

**Preserved Alternatives:**  
Other dependencies (e.g., `form_core` or `tune_unit` as prerequisites for `shape_joint`) remain untested and cannot be ruled out based on this single trajectory.  

**Actionable Insight:**  
Always execute `activate_joint` before `shape_joint` to avoid scrapping the workpiece. Reorder steps to ensure this dependency is met.
