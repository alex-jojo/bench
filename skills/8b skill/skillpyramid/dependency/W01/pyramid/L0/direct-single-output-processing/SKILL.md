---
name: direct-single-output-processing
description: |
  Execute a dedicated tool to produce a single output without prerequisites
---

### Direct Single-Output Processing
**Purpose**  
Perform direct processing of a single output using its dedicated tool when no prerequisites are required.

**When to Use**  
- Target requires a single output (e.g., `output:treat_core`, `output:form_core`)  
- No prerequisites are listed in the acceptance rule  
- Starting stock does not contain the required input  

**Inputs / Expected Context**  
- Explicit target output (e.g., `output:treat_core`)  
- No pre-existing outputs required for the target  
- Dedicated tool available for the output (e.g., `treat_core`, `form_core`, `activate_joint`)  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: target requires single output | provides: execute dedicated tool]  
2. Execute the dedicated tool for the target output (e.g., `treat_core`)  
3. Inspect to confirm the output is available via `episode_completed_operations`  
4. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm the target output appears in `available_outputs`  
- Ensure no prerequisites were missing (as per acceptance rules)  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable for single-output targets  
- Fails if prerequisites are missing or multiple outputs are required  
- Does not handle sequential workflows or dependencies  

**Output**  
- The specified output (e.g., `output:treat_core`) produced by the dedicated tool
