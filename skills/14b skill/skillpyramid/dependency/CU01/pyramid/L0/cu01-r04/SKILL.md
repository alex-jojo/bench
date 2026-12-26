---
name: dependency-cu01-cu01-r04
description: |
  Provisional Skill: Font Installation Dependency
---

### Provisional Skill: Font Installation Dependency

**Supported Rule**:  
Installing the Font component (`install_font`) succeeds when the Glyph component (`glyph_ready`) and Runtime (`runtime_ready`) are already present. This was observed in the trajectory where `install_glyph` was executed before `install_font`, enabling `font_ready` without voiding the image.

**Applicability**:  
- **Confirmed Prerequisite**: Glyph (`glyph_ready`) is required for Font installation.  
- **Confirmed Base**: Runtime (`runtime_ready`) is a pre-existing requirement (from `starting_stock`).  

**Unresolved Cases**:  
- The attempt to install PDF failed due to a "missing_processing_prerequisite," but the specific dependency is unknown. This could involve untested components (e.g., Layout, Export) or a missing sequence.  
- The evidence does not rule out alternative dependencies for PDF (e.g., requiring both Glyph and Text, or a different order).  

**Preserved Alternatives**:  
- The failure to install PDF does not invalidate the Font installation logic.  
- Other components (e.g., `install_text`, `install_layout`) may have independent or overlapping dependencies not tested in this case.  

**Observations**:  
- `install_glyph` → `glyph_ready` (valid).  
- `install_font` → `font_ready` (valid, with `glyph_ready` and `runtime_ready`).  
- `install_pdf` → `candidate_void` (invalid, but no explicit error details).  

**Conclusion**:  
Font installation requires Glyph and Runtime. PDF’s failure highlights unresolved dependencies, but this does not override the confirmed Font rule. Future tasks should test PDF’s prerequisites independently.
