---
name: dependency-w08-r04
description: |
  Produce shape_joint output using shape_joint tool after treating core
---

### Direct Shaping of Activated Joint  
**Purpose**  
Generate the `output:shape_joint` directly when the activated joint is available, with optional prior treatment of the core.

**When to Use**  
Valid for work orders requiring `output:shape_joint` as the deliverable, assuming the activated joint is preavailable in starting_stock. May include optional core treatment if required by the acceptance rule.

**Inputs / Expected Context**  
- Starting stock may contain `output:activate_joint` (required) or `output:treat_core` (optional).  
- No prerequisites required for direct shaping, though core treatment may be needed for certain workflows.

**Workflow**  
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. Run the shape_joint tool to produce `output:shape_joint`.  
3. Inspect available_outputs to confirm `output:shape_joint` is present.  
4. Submit via `finish_work_order` to complete the work order.

**Verification**  
- Confirm `output:shape_joint` is in `available_outputs` post-processing.  
- Ensure no missing_processing_prerequisite errors occur, particularly for core treatment if mandated.

**Constraints / Guardrails**  
- Reusing `treat-core-production` ensures single-use compliance for core treatment.  
- Repeating `shape_joint` when already present causes `candidate_void` failure.

**Output**  
- `output:shape_joint` produced directly via the shape_joint tool, with optional prior `output:treat_core` treatment.
