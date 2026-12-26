---
name: dependency-cu06-cu06-r15
description: |
  Ensures raster installation with flexible component ordering through prerequisite validation
---

### Provisional Skill: Raster Installation Dependency and Component Flexibility  

**Supported Rules:**  
1. **Raster Installation Necessity:** The `install_raster` tool must be executed to produce `raster_ready`, as the trajectory's success hinges on this step.  
2. **Independent Component Installation:** Non-essential components (e.g., `runtime`, `font`, `layout`) can be installed in any order before `raster_ready`, as their installation does not invalidate the workflow.  
3. **Submission Condition:** `submit_installation` is valid only when `raster_ready` is present, confirmed by the terminal outcome.  

**Observations:**  
- The trajectory installs `raster_ready` as the final step, aligning with the target output.  
- Other components (e.g., `runtime`, `font`, `layout`) are installed sequentially but are not prerequisites for `raster_ready`, as the workflow remains valid.  
- The system tolerates installing non-critical components before the target output, suggesting flexibility in installation order.  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing non-essential components before `raster_ready` affect resource allocation (e.g., work units)? The evidence does not confirm or refute this.  
- **Alternative Explanation:** The success might depend on implicit dependencies (e.g., `layout_ready` enabling `raster_ready`), but the trajectory does not explicitly validate this.  

**Applicability:**  
This skill applies to workflows requiring `raster_ready` as the sole mandatory output, with optional component installations allowed in any order. It does not establish a universal rule for all scenarios.

## Workflow
[reuse skill: prerequisite-validation-installation | when: installing raster-dependent components | provides: validated dependency chain]  
1. **Prerequisite Validation**: Use `inspect` to confirm `raster_ready` is not already present and that no critical dependencies are missing.  
2. **Sequential Installation**: Install `install_raster` to produce `raster_ready`, ensuring no prerequisites are violated.  
3. **Component Flexibility**: Install non-essential components (e.g., `runtime`, `font`, `layout`) in any order before `raster_ready`, as they do not invalidate the workflow.  
4. **Submission**: Execute `submit_installation` only when `raster_ready` is confirmed in `available_outputs`.  

## Verification  
- Confirm `raster_ready` is present in `available_outputs` before submission.  
- Validate that prerequisite validation steps were executed via the shared skill.  

## Constraints / Guardrails  
- Installing `raster_ready` with missing prerequisites voids the image.  
- Non-essential components may be reordered freely as long as `raster_ready` is final.  
- Work units are consumed per installation; insufficient units prevent further steps.
