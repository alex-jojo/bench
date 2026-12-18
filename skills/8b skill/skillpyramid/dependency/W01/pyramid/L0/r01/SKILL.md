---
name: dependency-w01-r01
description: |
  Provisional Skill: Direct Treated Core Production
---

### Provisional Skill: Direct Treated Core Production  
**Supported Rule**: If the work order targets `output:treat_core` and no prior processing steps are required, directly execute `treat_core` followed by `finish_work_order` for submission.  
**Applicability**: Valid when starting_stock contains no processed outputs and the target explicitly requires `output:treat_core`.  
**Observed Validity**: Confirmed in the trajectory (steps 2–4), where `treat_core` produced the required output, and `finish_work_order` accepted it without needing intermediate steps.  
**Untested Possibilities**:  
- Could other tools (e.g., `calibrate_bench`, `form_core`) precede `treat_core` in alternative workflows?  
- Might `inspect` reveal hidden dependencies not observed here?  
**Evidence Rules Out**:  
- Repeated use of `treat_core` or other tools after success would scrap the workpiece (per "single-use" constraint).  
- No intermediate outputs (e.g., `form_core`, `shape_joint`) were needed for this specific target.  
**Reservations**: This rule applies only to the stated target; other deliverables may require additional steps.
