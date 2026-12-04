---
name: dependency-cu11-cu11-r06
description: |
  Provisional Skill: Glyph Installation Prerequisites
---

### Provisional Skill: Glyph Installation Prerequisites

**Observed Conditions:**  
- The `install_glyph` action succeeded when executed first, producing `glyph_ready` without voiding the image.  
- Subsequent installations of `font`, `layout`, and `text` also succeeded, adding their respective outputs to `available_outputs`.  
- The `install_print` action failed with a `missing_processing_prerequisite`, voiding the image and ending the order.  

**Supported Rules:**  
1. **Glyph Installation Independence:** Installing `glyph` does not require prior components (as it succeeded immediately after starting stock).  
2. **Non-Interference of Optional Components:** Installing `font`, `layout`, and `text` did not invalidate prior steps or the image.  
3. **Prerequisite Dependency for Print:** The failure of `install_print` indicates a missing prerequisite not present in `available_outputs` (e.g., `export_ready`, `preview_ready`, or another untested component).  

**Unresolved Cases:**  
- The specific prerequisite for `install_print` is not identified (e.g., whether `export`, `preview`, or another component is required).  
- Whether other components (e.g., `runtime`, `font`, `layout`, `text`) are sufficient for `print` or if additional dependencies exist.  

**Preserved Alternatives:**  
- The missing prerequisite could be any uninstalled component (e.g., `export`, `raster`, or `screen`).  
- The task’s required output (`glyph_ready`) was achieved, but the episode ended due to an unrelated failed installation.  

**Applicability:**  
This skill applies to scenarios where installing non-core components (e.g., `print`) requires untested prerequisites, even if core components (e.g., `glyph`) are already satisfied.
