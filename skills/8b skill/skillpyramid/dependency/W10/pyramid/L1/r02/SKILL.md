---
name: dependency-w10-r02
description: |
  Provisional Skill: **Direct Core Formation When Treated Core is Available** using shared tool application
---

### Provisional Skill: **Direct Core Formation When Treated Core is Available**  
**Supported Rules**:  
- **Dependency Rule**: `form_core` requires `output:treat_core` as an input (already present in starting_stock).  
- **Submission Rule**: A local order targeting `output:form_core` can be finalized via `finish_work_order` once `form_core` is produced.  
- **Inspection Rule**: Confirming `output:form_core` and `output:treat_core` availability post-processing validates completion.  

**Applicability**:  
This skill applies when the starting_stock includes `output:treat_core` and the work order explicitly targets `output:form_core`. It avoids unnecessary steps (e.g., `calibrate_bench`, `shape_joint`) not required for this specific deliverable.  

**Unresolved Cases**:  
- If `output:treat_core` were missing, alternative steps (e.g., `treat_core`) would be needed, but this scenario is excluded here.  
- The role of `inspect` in verifying outputs is critical but not explicitly tied to other tools in this trajectory.  

**Evidence Rules Out**:  
- Repeating `form_core` after success would scrap the workpiece (per "single-use" constraint).  
- Using `deliver` instead of `finish_work_order` would fail, as `deliver` is for product/delivery orders, not local targets.  

**Alternative Explanations**:  
If the work order required additional steps (e.g., assembly or packaging), this trajectory would be incomplete. However, the terminal success confirms the minimal required steps were sufficient.

## Workflow
1. [reuse skill: direct-tool-application | when: `output:treat_core` in starting_stock and target is `output:form_core` | provides: direct tool execution]  
2. Submit via `finish_work_order` for local order completion  

## Verification
- Confirm `output:form_core` appears in `available_outputs` after execution  
- Ensure no missing prerequisites (e.g., `calibrate_bench` for `form_core`) are required  

## Constraints / Guardrails
- Input must be explicitly present in `starting_stock`  
- Single-use: Repeating the tool after success scrapes the workpiece  
- Only applicable to tools with direct outputs (e.g., `form_core`)
