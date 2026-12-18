---
name: dependency-w12-r12
description: |
  Shaped Joint Production via Treated Core using direct tool application
---

### Provisional Skill: Shaped Joint Production via Treated Core  

**Supported Rules:**  
- **Direct Use of Treated Core:** The `shape_joint` tool requires the `treated_core` output as a prerequisite.  
- **Excluded Steps:** Processing `form_core` or `assemble_unit` is unnecessary for `shape_joint` when `treated_core` is already available.  
- **Dependency Order:** `treated_core` must be present before invoking `shape_joint`.  

**Observations:**  
- Trajectory R12 failed when attempting `shape_joint` after `form_core` and `assemble_unit`, indicating these steps were irrelevant or conflicting.  
- The starting_stock explicitly stated `treated_core` was pre-existing, suggesting it is a direct input for `shape_joint`.  

**Unresolved Cases:**  
- **Alternative Path:** Could `shape_joint` require additional steps (e.g., calibration or tuning) not observed in this instance?  
- **Tool Dependencies:** Are there unlisted inputs for `shape_joint` (e.g., `calibrate_bench` or `tune_unit`) that might be required in other contexts?  

**Caveats:**  
- This skill applies only when `treated_core` is pre-existing. If `treated_core` is absent, `form_core` or `treat_core` may be necessary (but not tested here).  
- The failure in R12 does not confirm `shape_joint` cannot use `form_core` or `assemble_unit` in other scenarios.  

**Recommendation:**  
Prioritize `treated_core` availability before invoking `shape_joint`. Avoid unnecessary steps like `form_core` or `assemble_unit` unless their outputs are explicitly required by downstream tools.

## Purpose
Produce a shaped joint using the `shape_joint` tool when `treated_core` is available, leveraging direct tool application.

## When to Use
- `treated_core` is present in starting_stock or previous outputs  
- No calibration, core-forming, or assembly steps are required  
- Direct tool invocation is sufficient for the target deliverable  

## Inputs / Expected Context
- `treated_core` output available (from `treat_core` or starting_stock)  
- No prior processing operations listed in starting_stock for `shape_joint`  
- No conflicting dependencies or prerequisites observed  

## Workflow
1. [reuse skill: direct-tool-application-without-prerequisites | when: treated_core is available | provides: shape_joint output]  
2. Confirm `output:shape_joint` is present in available_outputs  
3. Submit the completed output via `finish_work_order` or `deliver` as appropriate  

## Verification
- Confirm `output:shape_joint` appears in inspection reports  
- Validate submission success via delivery acceptance  
- Ensure no unnecessary processing steps (e.g., `form_core`, `assemble_unit`) were executed  

## Constraints / Guardrails
- Only applicable when `treated_core` is pre-existing  
- Relies on `direct-tool-application-without-prerequisites` for tool execution  
- Does not handle workflows requiring calibration, core-forming, or assembly  
- Cannot account for hidden dependencies not detected in starting_stock  

## Output
- `output:shape_joint` produced via direct tool application  
- Submission confirmation via `finish_work_order` or `deliver`
