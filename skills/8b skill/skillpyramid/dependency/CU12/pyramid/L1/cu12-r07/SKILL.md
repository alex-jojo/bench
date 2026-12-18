---
name: dependency-cu12-cu12-r07
description: |
  Sequential Component Installation for Layout Readiness with Glyph Reuse
---

### Provisional Skill: Sequential Component Installation for Layout Readiness with Glyph Reuse  

**Supported Rules**:  
1. **Installation Order Dependency**: Components must be installed in the sequence `runtime → [reuse install-glyph] → font → layout` to ensure prerequisites are met before installing `layout_ready`. This order aligns with observed trajectories where each step builds on prior installations.  
2. **Single-Use Installation**: Installing a component that is already available (e.g., re-installing `runtime_ready`) voids the image. Thus, each tool must be used exactly once in the correct sequence.  
3. **Submission Trigger**: Once `layout_ready` is installed, `submit_installation` can be called immediately, as the required output is fulfilled.  

**Observed Validations**:  
- The trajectory confirms that installing `runtime`, reusing `install-glyph`, `font`, and `layout` in sequence produces the required `layout_ready` output without voiding the image.  
- The final submission was accepted, validating the completeness of the installation chain.  

**Unresolved Cases**:  
- **Alternative Orders**: Other installation sequences (e.g., `font → runtime → layout`) might also work if dependencies exist, but this instance does not test such possibilities.  
- **Prerequisite Dependencies**: The evidence does not explicitly confirm whether `layout` depends on `runtime`, `glyph`, or `font`. The observed success could be coincidental or due to implicit dependencies.  

**Caveats**:  
- This skill applies to the specific case where `starting_stock` is empty and all components are locked. Variations in initial conditions (e.g., pre-installed components) may require adjustments.  
- The example does not rule out scenarios where `layout_ready` could be achieved without installing `runtime`, `glyph`, or `font`, but such cases remain untested.

**Workflow Adjustments**:  
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]  
3. Install `font_ready` using `install_font`.  
4. Install `layout_ready` using `install_layout`.  

**Verification**:  
Check `available_outputs` for `glyph_ready`, `font_ready`, and `layout_ready` after installation.  

**Constraints / Guardrails**:  
- Installing `glyph_ready` without `runtime_ready` voids the image.  
- This skill is atomic and cannot be reordered with other installations.  
- Reuse of `install-glyph` must occur immediately after `runtime_ready` is installed.
