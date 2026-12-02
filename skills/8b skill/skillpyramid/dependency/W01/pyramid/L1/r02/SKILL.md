---
name: dependency-w01-r02
description: |
  Formed Core Production via Treated Core Input
---

### Provisional Skill: Formed Core Production via Treated Core Input  
**Purpose**  
Produce `output:form_core` directly from pre-existing `output:treat_core` using the dedicated `form_core` tool.  

**When to Use**  
- `output:treat_core` is present in starting_stock  
- Target output is `output:form_core`  
- No prerequisites or sequential processing required  

**Inputs / Expected Context**  
- `output:treat_core` in starting_stock  
- No other pre-existing outputs required for `output:form_core`  
- `form_core` tool is available  

**Workflow**  
[reuse skill: direct-single-output-processing | when: target is form_core | provides: direct processing of form_core]  

**Verification**  
- Confirm `output:form_core` appears in `available_outputs`  
- Ensure no prerequisites were missing (as per acceptance rules)  

**Constraints / Guardrails**  
- Only applicable when `output:treat_core` is pre-existing  
- Fails if `output:treat_core` is absent or multiple outputs are required  
- Does not handle sequential workflows or dependencies  

**Output**  
- `output:form_core` produced by the `form_core` tool
