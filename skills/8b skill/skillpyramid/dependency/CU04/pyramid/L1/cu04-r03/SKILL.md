---
name: dependency-cu04-cu04-r03
description: |
  Provisional Skill: Font Installation Dependency Sequence with Reused Prerequisites
---

### Provisional Skill: Font Installation Dependency Sequence  
**Supported Rules:**  
1. **Prerequisite Installation:** To achieve `font_ready`, install `runtime_ready` and `glyph_ready` before `font_ready`.  
2. **Order Sensitivity:** Install components in the sequence `runtime → glyph → font` to avoid voiding the image.  
3. **Minimal Installation:** Only install components explicitly required for the target output (`font_ready`), reusing supplied outputs where possible.  

**Observations Establish:**  
- The trajectory successfully installs `runtime`, `glyph`, and `font` in sequence, producing `font_ready` and completing the task.  
- Installing `runtime` and `glyph` first avoids voiding the image, implying they are prerequisites for `font`.  
- The final submission confirms acceptance of the image with all required outputs.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., `glyph → runtime → font`) might also work if dependencies are met.  
- Other components (e.g., `preview`, `layout`) could be installed independently without affecting the Font task.  

**Resolved Cases:**  
- Installing `font` without `runtime` or `glyph` would void the image (evidence rules this out).  
- A single example (this trajectory) does not confirm an "always" rule, but the observed sequence is valid.  

**Preserved Alternatives:**  
- Dependencies might be implicit (e.g., `font` requires `glyph` for rendering, `runtime` for execution).  
- Work unit constraints or resource availability could alter the optimal sequence.

## Workflow
1. [reuse skill: install-runtime-glyph | when: font_ready requires runtime and glyph | provides: runtime and glyph installed]
2. Install `font_ready` using install_font tool.

## Verification
Confirm `font_ready` is present in available_outputs after the reused sequence completes.

## Constraints / Guardrails
- Must install `runtime_ready` and `glyph_ready` via the reused skill before `font_ready`.
- Installing `font` without both prerequisites voids the image.
- Only proceed if the reused skill's prerequisites are met to avoid voiding the image.
