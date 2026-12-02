---
name: dependency-w01-r01
description: |
  Direct Processing for Single-Output Targets using reusable atomic operation
---

### Direct Processing for Single-Output Targets  
**Purpose**  
Execute a single-output target using the canonical direct-single-output-processing skill when no prerequisites are required.

**When to Use**  
- Target requires a single output (e.g., `output:treat_core`, `output:form_core`)  
- No prerequisites are listed in the acceptance rule  
- Starting stock does not contain the required input  

**Inputs / Expected Context**  
- Explicit target output (e.g., `output:treat_core`)  
- No pre-existing outputs required for the target  
- Dedicated tool available for the output (e.g., `treat_core`, `form_core`, `activate_joint`)  

**Workflow**  
[reuse skill: direct-single-output-processing | when: single-output target with no prerequisites | provides: dedicated tool execution]  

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
