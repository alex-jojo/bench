---
name: dependency-w09-r03
description: |
  Delegate direct tool execution for producing `output:activate_joint` using the shared pattern defined in `direct-tool-execution`
---

### Provisional Skill: Direct Activation for Target Output  
**Purpose**  
Delegate direct tool execution for producing `output:activate_joint` using the shared pattern defined in `direct-tool-execution`.  

**When to Use**  
- When the work order requires `output:activate_joint` and prerequisites are confirmed via inspection.  
- When no intermediate steps (e.g., calibration, shaping) are mandated by the acceptance rule.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` that includes all prerequisites for `activate_joint`.  
- The target output `output:activate_joint` must be explicitly defined in the work order.  

**Workflow**  
[reuse skill: direct-tool-execution | when: target is activate_joint and prerequisites are met | provides: direct tool execution]  

**Verification**  
- Confirm `output:activate_joint` is in `available_outputs` after execution.  
- Ensure no prerequisites are missing, as indicated by inspection reports.  

**Constraints / Guardrails**  
- **Instance-specific**: This rule applies only when prerequisites are explicitly confirmed via inspection.  
- **No Redundancy**: Avoid executing this skill if prerequisites are unverified.  
- **Tool-Specific**: The target tool must be `activate_joint`.  

**Output**  
- The target output `output:activate_joint` produced directly by `activate_joint`, ready for reuse or submission.
