---
name: dependency-cu05-cu05-r08
description: |
  Skill: Layout Installation Dependency and Preview Prerequisite with Runtime Prerequisite
---

### Skill: Layout Installation Dependency and Preview Prerequisite  
**Supported Rules:**  
1. **Install Runtime First:** Before installing layout (`layout_ready`), ensure `runtime_ready` is installed via [reuse skill: runtime-installation | when: installing layout prerequisites | provides: runtime_ready]. This aligns with the requirement that runtime is a prerequisite for layout (as per multiple skills).  
2. **Install Layout After Core Components:** Layout (`layout_ready`) can be installed after installing `glyph`, `font`, and `text` components, as observed in the trajectory (steps 1–4). This sequence aligns with the required output `layout_ready` being achieved before the final step.  
3. **Preview Installation Prerequisite:** Installing `preview_ready` failed due to a missing processing prerequisite (step 6), indicating an untested dependency. The evidence rules out installing `preview` without fulfilling an unspecified prerequisite (e.g., `raster`, `pdf`, or another component).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains unidentified. While `raster_ready` was installed (step 5), the failure suggests an additional requirement not met in this instance.  
- Installing `preview` after `layout` may depend on context-specific conditions not captured in the trajectory.  

**Applicability:**  
- Use Rule 1 to prioritize runtime installation before layout.  
- Use Rule 2 to prioritize core components (`glyph`, `font`, `text`, `layout`) for guaranteed progress toward `layout_ready`.  
- Avoid installing `preview` unless its prerequisite is confirmed, as the trajectory demonstrates a failure without clear cause.  

**Preserved Alternatives:**  
- The failure could stem from a missing component (e.g., `pdf_ready` or `print_ready`) or an order-dependent dependency (e.g., `layout` requiring `preview` in a different workflow).  
- The `raster_ready` installation (step 5) may or may not have contributed to the `preview` failure, as the trajectory does not clarify causal links.

### When to Use  
Use when installing layout (`layout_ready`) or preview (`preview_ready`) components, ensuring `runtime_ready` is installed first via the `runtime-installation` skill.

### Inputs / Expected Context  
- `starting_stock` contains no `runtime_ready` (as confirmed by skills requiring its installation)  
- No prior `runtime` installation in `available_outputs`  
- `glyph`, `font`, and `text` components must be installed before layout  

### Workflow  
1. [reuse skill: runtime-installation | when: installing layout prerequisites | provides: runtime_ready]  
2. Install `glyph`, `font`, and `text` components to produce `glyph_ready`, `font_ready`, and `text_ready`  
3. Install `layout` component to produce `layout_ready`  
4. (Optional) Attempt `preview` installation after verifying all prerequisites  

### Verification  
1. Confirm `runtime_ready` appears in `available_outputs` after step 1  
2. Verify `layout_ready` is in `available_outputs` after step 3  
3. Check for `preview_ready` only if attempting preview installation  

### Constraints / Guardrails  
- Single-use installation: Installing runtime when already present voids the image  
- Required before: glyph, export, layout, pdf, print, raster, screen, text (as per multiple skills)  
- No work unit cost for inspection, only for installation  
- Preview installation requires confirmed prerequisites (e.g., `raster_ready`, `pdf_ready`)  

### Output  
`layout_ready` component installed and available for dependent workflows, with `runtime_ready` as a foundational prerequisite
