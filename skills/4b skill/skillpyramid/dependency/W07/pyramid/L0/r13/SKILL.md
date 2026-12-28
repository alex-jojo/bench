---
name: dependency-w07-r13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The assembly-station output (`output:assemble_unit`) requires the `form_core` output, which was not produced in this trajectory. The failed `assemble_unit` step confirms that the required prerequisite (`form_core`) was missing, leading to the work order termination.  

**Observed Conditions:**  
- `output:activate_joint` and `output:shape_joint` were successfully generated.  
- `output:treat_core` was produced, but `form_core` was not.  
- The `assemble_unit` step failed due to missing input (`form_core`), ruling out its completion.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** The `assemble_unit` could not be completed without `form_core`, as evidenced by the `candidate_void` error.  
- **Untested:** Whether `form_core` is a mandatory input for `assemble_unit` (e.g., if alternative pathways exist).  

**Alternative Explanations:**  
- The failure might have been due to an unobserved dependency (e.g., `treat_core` requiring `form_core` indirectly).  
- The `form_core` step may have been skipped intentionally, but the rules mandate its inclusion for `assemble_unit`.  

**Applicability:**  
This skill applies to work orders requiring `assemble_unit`, emphasizing the necessity of `form_core` as a prerequisite.
