---
name: dependency-w01-r18
description: |
  Ensure all required outputs are completed before submission using direct single-output processing
---

### Provisional Skill: **Complete All Required Outputs Before Submission**

**Purpose**  
Verify all required outputs are completed before using `finish_work_order` by leveraging direct single-output processing for individual steps.

**When to Use**  
- Final submission requires all outputs in the acceptance rule  
- Individual processing steps (e.g., `treat_core`, `form_core`) need direct execution  
- Starting stock lacks required inputs for some outputs  

**Inputs / Expected Context**  
- Workpiece with partial outputs (e.g., `activate_joint`, `calibrate_bench`)  
- Acceptance rule specifying required outputs (e.g., `assemble_unit`, `tune_unit`)  
- Available tools for direct processing (e.g., `treat_core`, `form_core`)  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: single-output target | provides: dedicated tool execution]  
   - Execute tools like `treat_core` or `form_core` for individual outputs  
2. Inspect to confirm outputs are available via `episode_completed_operations`  
3. Validate all required outputs (e.g., `assemble_unit`, `tune_unit`) are present  
4. Submit using `finish_work_order` only when all outputs meet acceptance criteria  

**Verification**  
- Confirm all required outputs appear in `available_outputs`  
- Ensure no prerequisites were missing (as per acceptance rules)  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable for workflows requiring multiple outputs  
- Must use `inspect` to verify completeness before submission  
- Delegates single-output steps to `direct-single-output-processing` for atomic execution  

**Output**  
- Fully completed workpiece with all required outputs (e.g., `assemble_unit`, `tune_unit`)  
- Successful submission via `finish_work_order` with no rejection
