---
name: dependency-cu08-cu08-r05
description: |
  Ensures glyph readiness by reusing the shared component installation sequence
---

### Provisional Skill: Prerequisite Installation for Glyph Readiness  
**Purpose**  
Guarantees glyph readiness by reusing the shared component installation sequence for foundational elements.  

**When to Use**  
When glyph_ready is required as a prerequisite for higher-level outputs like export_ready or print_ready.  

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of the seven shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: install core components | provides: runtime, glyph, font, text, layout, raster, pdf]  
2. Inspect to confirm `glyph_ready` and all seven shared components are in `available_outputs`  
3. Submit installation for higher-level outputs requiring `glyph_ready`  

**Verification**  
Confirm `glyph_ready` and all seven shared components (`runtime_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, `pdf_ready`) are in `available_outputs` before proceeding.  

**Constraints / Guardrails**  
- Strict dependency on the shared sequence: skipping or reordering steps voids the image  
- All seven components must be installed exactly once via the shared sequence  
- No independent installations allowed; must use the canonical sequence  

**Output**  
`glyph_ready` and all seven shared components ready for use in downstream tasks
