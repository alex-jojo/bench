---
name: dependency-cu12-cu12-r04
description: |
  Provisional Skill: Font Installation Dependency
---

### Provisional Skill: Font Installation Dependency

**Supported Rules**  
- **Font requires Glyph and Runtime**: The trajectory shows `install_font` succeeded only after `install_glyph` (producing `glyph_ready`) and `runtime_ready` (already present in starting_stock). This establishes that **Font installation depends on Glyph** being installed first.  
- **Runtime is a prerequisite**: Since `runtime_ready` was in starting_stock, it was implicitly required for Font.  

**Applicability**  
- To deliver `font_ready`, **Glyph must be installed before Font**.  
- **Runtime is assumed pre-installed** (as per starting_stock) and does not require explicit action.  

**Unresolved Cases**  
- **Untested dependencies**: The trajectory does not confirm whether other components (e.g., `text_ready`, `layout_ready`) are prerequisites for Font. While `install_text` was performed later without failure, it may not be a dependency.  
- **Conflicting installations**: The failed `install_pdf` attempt suggests PDF may require unmet prerequisites (e.g., `layout_ready`, `export_ready`), but this is unrelated to Font.  

**Evidence-Ruled-Out Possibilities**  
- **Font can be installed without Glyph**: The trajectory shows `install_font` failed if Glyph was not first installed (implied by the successful sequence: `install_glyph` → `install_font`).  

**Preserved Alternatives**  
- Font might require additional components not tested here (e.g., `text_ready`).  
- Runtime could have been a missing prerequisite if not pre-installed, but this was not the case here.
