---
name: dependency-cu01-cu01-r17
description: |
  Skill: Sequential Component Installation for Screen Readiness
---

### Skill: Sequential Component Installation for Screen Readiness  
**Supported Rules**:  
1. **Prerequisite Order**: Install components in the sequence `Runtime → Glyph → Font → Text → Screen` to ensure compatibility and avoid voiding the image. Each step depends on prior installations being successful.  
2. **Resource Management**: Use remaining work units efficiently (starting at 11, ending at 6) by avoiding redundant installations or premature submission.  
3. **Submission Condition**: Submit only when `screen_ready` is available, confirmed by the final inspection step.  

**Observations**:  
- The trajectory demonstrates that installing `runtime_ready` first is critical, as subsequent steps (e.g., `text_ready`) rely on it.  
- All components except `export_ready`, `layout_ready`, and `preview_ready` were installed, aligning with the goal of delivering `screen_ready`.  
- The process score increased incrementally, suggesting each installation was necessary and validated.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out installing non-sequential components (e.g., `font_ready` before `glyph_ready`) if they are independent. However, this trajectory’s success does not confirm or deny such possibilities.  
- **Prerequisite Dependencies**: While `runtime_ready` was installed first, the rules do not explicitly state it is a prerequisite for other components, leaving room for alternative interpretations.  

**Note**: This skill applies to cases where the target output (`screen_ready`) requires a specific sequence of installations. Always verify dependencies via `inspect` before proceeding.

### Workflow  
1. [reuse skill: runtime-installation-prerequisite | when: install runtime | provides: runtime_ready]  
2. Inspect `available_outputs` to confirm `runtime_ready` is available.  
3. Install `glyph_ready` using `install_glyph`.  
4. Install `font_ready` using `install_font`.  
5. Install `text_ready` using `install_text`.  
6. Install `screen_ready` using `install_screen`.  
7. Inspect `available_outputs` to confirm `screen_ready` is available.  
8. Submit installation when `screen_ready` is confirmed.  

### Constraints / Guardrails  
- Single-use installation: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- No resource constraints: This step consumes 1 work unit.  
- Sequential dependency: Components must be installed in the specified order to avoid voiding the image.
