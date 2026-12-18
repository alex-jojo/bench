---
name: dependency-cu04-cu04-r04
description: |
  Font Installation Dependency with Prerequisite Automation using shared runtime/glyph installation
---

### Provisional Skill: Font Installation Dependency  
**Supported Rules:**  
- **Font Installation Prerequisite:** The `install_font` tool requires prior installation of `glyph_ready` and `runtime_ready`, achieved through [reuse skill: install-runtime-glyph | when: font_ready prerequisites | provides: runtime and glyph installation].  
- **Independent Installations:** Components like `text_ready` can be installed independently once prerequisites are met, as `install_text` succeeded without conflicts.  

**Applicability:**  
- Valid for work orders requiring `font_ready` where `glyph_ready` and `runtime_ready` are present in starting_stock or installed beforehand.  
- Applicable when the target output is explicitly `font_ready`, and other components (e.g., `text_ready`) are optional.  

**Unresolved Cases:**  
- **PDF Installation Failure:** The attempt to install `pdf_ready` failed due to a missing prerequisite, but the specific dependency (e.g., `layout_ready` or `raster_ready`) remains undetermined.  
- **Work Unit Constraints:** The trajectory consumed 3 work units (initial 11 → 8 remaining), but the failure occurred after 4 steps. This does not establish a general rule about work unit thresholds for PDF installation.  

**Caveats:**  
- A single instance cannot confirm whether `pdf_ready` requires additional components beyond those listed.  
- The success of `install_font` does not guarantee it will always succeed in other contexts without verifying prerequisite availability.  

**Observations:**  
- `install_font` completed successfully after `install_glyph` and `runtime_ready` were installed via [reuse skill: install-runtime-glyph | when: font_ready prerequisites | provides: runtime and glyph installation].  
- `install_pdf` failed with a "missing_processing_prerequisite" error, but the specific missing component remains undetermined.
