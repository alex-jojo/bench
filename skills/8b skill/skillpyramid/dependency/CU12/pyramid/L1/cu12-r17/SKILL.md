---
name: dependency-cu12-cu12-r17
description: |
  Sequential Component Installation for Screen Readiness with Glyph Reuse
---

### Provisional Skill: Sequential Component Installation for Screen Readiness with Glyph Reuse  
**Supported Rules:**  
1. **Prerequisite Chain:** Install components in an order that satisfies dependencies for the final required output (`screen_ready`). Observed sequence: `runtime`, `glyph`, `font`, `text`, `raster`, `screen`.  
2. **Minimal Installation:** Only install components necessary for the target output (`screen_ready`), reusing supplied outputs and avoiding redundant steps.  
3. **Submission Timing:** Submit only after all required outputs are available (`screen_ready` and any prerequisites).  

**Workflow**  
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]  
3. Install `font_ready` using `install_font`.  
4. Install `text_ready` using `install_text`.  
5. Install `raster_ready` using `install_raster`.  
6. Install `screen_ready` using `install_screen`.  

**Verification**  
Check `available_outputs` for `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, and `screen_ready` after installation.  

**Constraints / Guardrails**  
- Installing `screen` before its prerequisites (e.g., `runtime`, `font`) would void the image.  
- Redundant components (e.g., `export`, `pdf`) are unnecessary and waste work units.  
- Glyph installation must occur after `runtime_ready` via the `install-glyph` skill.  

**Output**  
`screen_ready` for use in workflows requiring screen output.
