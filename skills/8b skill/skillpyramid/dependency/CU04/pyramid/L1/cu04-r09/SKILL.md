---
name: dependency-cu04-cu04-r09
description: |
  Skill: Sequential Component Installation for PDF Readiness
---

### Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules**:  
1. **Dependency Chain**: Install components in the order `Runtime → Glyph → Font → Text → Layout → PDF` to ensure all prerequisites for `pdf_ready` are met. This sequence aligns with the observed trajectory where each step added a required output without voiding the image.  
2. **Prerequisite Enforcement**: Installing a component with missing prerequisites (e.g., installing `pdf_ready` before `layout_ready`) permanently voids the image. Thus, all components listed in the trajectory must be installed before submission.  
3. **Independent Reordering**: While the observed sequence worked, independent installations may be reordered if dependencies are satisfied (e.g., `Runtime` is a foundational component, but others like `Font` or `Text` might be optional).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out other valid sequences (e.g., installing `Font` before `Glyph` if no dependency exists between them).  
- **Work Unit Constraints**: The trajectory used 6 work units (initial 11 → final 5). A different order might require more or fewer units if steps with higher costs are prioritized.  

**Observations**:  
- The trajectory successfully installed all components required for `pdf_ready` without voiding the image.  
- The final submission was accepted, confirming the sequence met the target.  
- No irreversible failures occurred, preserving the image until submission.  

**Caveats**:  
- A single successful trajectory does not confirm this order is universally optimal.  
- Missing components (e.g., skipping `Layout`) would invalidate the image, but the evidence does not test this scenario.

### Purpose
Provides a reusable sequence for installing components required to achieve `pdf_ready`, including font_ready and its prerequisites.

### When to Use
When installing `pdf_ready` requires the full sequence of `Runtime → Glyph → Font → Text → Layout → PDF` components.

### Inputs / Expected Context
Available outputs must include `runtime_ready` and `glyph_ready`, or they must be installable from starting_stock. Ensure all prerequisites for `font_ready` are met before proceeding.

### Workflow
1. [reuse skill: install-runtime-glyph | when: font_ready required | provides: runtime and glyph prerequisites]
2. Install font_ready using install_font tool.
3. Install text_ready using install_text tool.
4. Install layout_ready using install_layout tool.
5. Install pdf_ready using install_pdf tool.

### Verification
Confirm `pdf_ready` is present in available_outputs and all intermediate components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) are installed in sequence.

### Constraints / Guardrails
- Must install `runtime_ready` and `glyph_ready` before `font_ready` (handled by reused skill).
- Installing `font_ready` without prerequisites voids the image.
- Only install `text_ready` after `font_ready` is complete.
- All components must be installed before submission to avoid voiding the image.

### Output
pdf_ready installed, fulfilling the target output for PDF readiness.
