---
name: dependency-w07-r12
description: |
  Execute shape_joint only after confirming availability of calibrate_bench or activate_joint via direct tool execution
---

### Shape Joint Requires Calibration or Activation

**Purpose**  
Delegate `shape_joint` execution to the `direct-tool-execution` skill only after verifying availability of `calibrate_bench` or `activate_joint` through inspection.

**When to Use**  
When `shape_joint` fails due to missing prerequisites, and `treat_core`/`form_core` are already available.  

**Inputs / Expected Context**  
- `treat_core` and `form_core` must be in `available_outputs` (from starting stock or prior processing).  
- `calibrate_bench` or `activate_joint` must be confirmed via `inspect` before proceeding.  

**Workflow**  
1. Confirm prerequisites via `inspect` to verify availability of `calibrate_bench` or `activate_joint`.  
2. [reuse skill: direct-tool-execution | when: shape_joint | provides: shaped joint]  
3. Validate `shape_joint` output appears in `available_outputs` after successful execution.  

**Verification**  
Confirm `shape_joint` output appears in `available_outputs` after successful execution.  

**Constraints / Guardrails**  
- Direct tool execution requires explicit prerequisite confirmation via `inspect`.  
- Cannot bypass prerequisite checks; `shape_joint` will fail without `calibrate_bench` or `activate_joint`.  

**Output**  
`output:shape_joint` if prerequisites are satisfied; otherwise, unresolved dependency error.
