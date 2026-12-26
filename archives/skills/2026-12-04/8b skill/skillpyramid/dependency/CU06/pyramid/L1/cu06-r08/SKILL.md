---
name: dependency-cu06-cu06-r08
description: |
  Ensures preview installation prerequisites are validated through delegated dependency checks using a shared atomic skill
---

### Provisional Skill: **Preview Installation Prerequisite Dependency**  
**Supported Rules:**  
- **Install Preview Only After Confirming All Prerequisites** (e.g., `layout_ready`, `raster_ready`, or other unobserved dependencies).  
- **Failure to Install Preview Indicates Missing Prerequisites** (observed in this case).  

**Applicability:**  
- Applies when `preview_ready` is attempted without explicit confirmation of required dependencies.  
- Relevant for workflows requiring `preview_ready` as a final step.  

**Unresolved Cases:**  
- The exact prerequisite(s) for `preview_ready` are not specified in the evidence.  
- The failure could stem from unobserved dependencies (e.g., `export_ready`, `font_ready`, or interactions with `layout_ready`).  

**Evidence Rules Out:**  
- Installing `preview_ready` after `layout_ready` and `raster_ready` alone is insufficient.  
- The sequence of installing `glyph`, `font`, `text`, `layout`, and `raster` does not satisfy `preview`'s prerequisites.  

**Action Guidance:**  
- [reuse skill: prerequisite-validation-installation | when: installing preview_ready | provides: validated dependency chain]  
- Inspect `available_outputs` before installing `preview_ready` to verify all dependencies.  
- Avoid installing `preview` unless the exact prerequisites are confirmed.

**Workflow**  
1. **Delegate to Shared Validation**: Use [reuse skill: prerequisite-validation-installation] to validate dependencies for `preview_ready`.  
2. **Inspect Prerequisites**: Confirm `layout_ready`, `raster_ready`, and other required components exist in `available_outputs`.  
3. **Sequential Installation**: Proceed only after validated dependencies are met, following the shared skill's dependency chain enforcement.  

**Verification**  
- Confirm `available_outputs` includes all required components before installation.  
- Validate submission occurs only after all dependencies are satisfied via the shared skill's checks.  

**Constraints / Guardrails**  
- Installing `preview_ready` without prerequisite validation via the shared skill voids the image.  
- The shared skill enforces dependency resolution before allowing component installation.  
- Work units are consumed per installation step as defined by the shared skill's workflow.  

**Output**  
- `available_outputs` with validated dependencies for `preview_ready`  
- Ensured dependency chain integrity through shared atomic validation
