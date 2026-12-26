---
name: dependency-cu01-cu01-r11
description: |
  Sequential Component Installation for Preview Readiness with Runtime Prerequisite
---

### Provisional Skill: Sequential Component Installation for Preview Readiness with Runtime Prerequisite  
**Supported Rules**:  
1. **Dependency Order**: Install components in the sequence `runtime → glyph → font → text → screen → preview` to ensure prerequisite outputs are available before installing `preview_ready`.  
2. **Single-Use Installation**: Installing a component that is already ready voids the image, so verify availability via `inspect` before each `install_*` action.  
3. **Submission Condition**: Submit only when `preview_ready` is in `available_outputs` and all required outputs are fulfilled.  

**Observations**:  
- The trajectory successfully installs `preview_ready` after sequentially installing dependent components, with each step increasing `available_outputs` and reducing `work_units`.  
- The final submission was accepted, confirming the sequence meets the task’s requirements.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The evidence does not confirm whether `preview_ready` requires specific prior components (e.g., `screen_ready` or `text_ready`). Other sequences might work if dependencies exist.  
- **Reordering Validity**: While the observed order succeeded, independent installations may be reordered legally (per instructions), but this example does not test such alternatives.  

**Excluded Possibilities**:  
- Installing `preview_ready` before `runtime_ready` or other components would violate the single-use rule, as the trajectory shows no such attempt.  
- A "never" rule for component order is invalid; this example only demonstrates one valid path.  

**Applicability**: This skill applies to work orders requiring `preview_ready` where component dependencies are implicit but unspecified. Use with caution in cases where explicit dependencies may exist.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: runtime prerequisite | provides: runtime_ready]  
2. Verify `runtime_ready` is in `available_outputs` via `inspect`.  
3. Install `glyph_ready` using `install_glyph`.  
4. Verify `glyph_ready` is in `available_outputs` via `inspect`.  
5. Install `font_ready` using `install_font`.  
6. Verify `font_ready` is in `available_outputs` via `inspect`.  
7. Install `text_ready` using `install_text`.  
8. Verify `text_ready` is in `available_outputs` via `inspect`.  
9. Install `screen_ready` using `install_screen`.  
10. Verify `screen_ready` is in `available_outputs` via `inspect`.  
11. Install `preview_ready` using `install_preview`.  
12. Verify `preview_ready` is in `available_outputs` via `inspect`.  
13. Submit the work order when all required outputs are fulfilled.  

## Constraints / Guardrails
- Single-use installation: Installing `runtime_ready` again after it is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- No resource constraints: This step consumes 1 work unit.  
- Reuse reference: `runtime-installation-prerequisite` must complete successfully before proceeding to install subsequent components.
