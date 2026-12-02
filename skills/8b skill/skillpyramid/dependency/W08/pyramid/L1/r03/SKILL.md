---
name: dependency-w08-r03
description: |
  Activated Joint Production with Core Treatment
---

### Activated Joint Production with Core Treatment  
**Purpose**  
Generate `output:activate_joint` while incorporating core treatment as a prerequisite step.

**When to Use**  
Valid for work orders requiring `output:activate_joint` as the deliverable, with or without core treatment as a prerequisite.

**Inputs / Expected Context**  
- Starting stock may contain `output:activate_joint` (optional).  
- No prerequisites required for direct production, but `treat_core` may be needed for extended workflows.

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core needed | provides: treat_core]  
2. Run the activate_joint tool to produce `output:activate_joint`.  
3. Inspect available_outputs to confirm `output:activate_joint` is present.  
4. Submit via `finish_work_order` to complete the work order.

**Verification**  
- Confirm `output:activate_joint` is in `available_outputs` post-processing.  
- Ensure no missing_processing_prerequisite errors occur during core treatment or activation.

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance for core treatment.  
- Direct use of `activate_joint` tool ensures single-use compliance for joint activation.  
- Repeating `treat_core` or `activate_joint` when already present causes `candidate_void` failure.

**Output**  
- `output:activate_joint` produced directly via the activate_joint tool, with prerequisite `treat_core` handled through reuse.
