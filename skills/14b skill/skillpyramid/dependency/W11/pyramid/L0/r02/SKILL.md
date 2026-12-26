---
name: dependency-w11-r02
description: |
  Provisional Skill: Form Core Output Production
---

### Provisional Skill: Form Core Output Production

**Established Rules**  
- The `form_core` tool is required to produce the `output:form_core` target. Observations confirm that executing `form_core` successfully generates the required output (Step 2).  
- Inspection (`inspect`) is used to validate available outputs and confirm processing completion before submission (Steps 1 and 3).  
- The `finish_work_order` tool is used to submit the target once the required output is available (Step 4).  

**Applicability**  
- This sequence applies when the target is a single output (`output:form_core`) and the starting stock already includes prerequisites (e.g., `output:treat_core` was pre-present).  
- No other tools (e.g., `treat_core`, `calibrate_bench`) were required for this specific target, but their necessity in other contexts remains untested.  

**Unresolved Cases**  
- **Untested Possibility**: Whether `output:treat_core` is a prerequisite for `form_core` (though it was pre-present here, its role is unverified).  
- **Evidence-Ruled Out**: No need for assembly, packaging, or joint-related tools for this target.  

**Alternative Explanations**  
- The presence of `output:treat_core` in starting stock might be coincidental or unrelated to `form_core` execution.  
- Other workflows (e.g., involving `treat_core` as a dependent step) could exist but are not confirmed by this trajectory.  

**Preserved Dependencies**  
- `form_core` → `output:form_core` (directly observed).  
- `inspect` confirms post-processing state before submission.  

**Note**: This skill is specific to the `output:form_core` target and does not generalize to other product rules or dependencies not tested here.
