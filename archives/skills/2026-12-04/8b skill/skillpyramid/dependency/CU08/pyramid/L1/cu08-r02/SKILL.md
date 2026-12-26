---
name: dependency-cu08-cu08-r02
description: |
  Skill: Export Installation Dependency on Layout Component with Text Readiness
---

### Skill: Export Installation Dependency on Layout Component  
**Supported Rules:**  
- **Install Export** requires **layout_ready** as a prerequisite (untested possibility).  
- **Missing prerequisites** during installation void the image and end the order.  
- **Independent installations** (e.g., font, text) do not satisfy export dependencies.  

**Observations:**  
- The trajectory failed when installing `export_ready` due to a "missing_processing_prerequisite" error.  
- At the time of the failed install, available outputs included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but **layout_ready** was absent.  
- The error rules out dependencies already present (font, glyph, runtime, text) as the cause.  

**Unresolved Cases:**  
- The exact prerequisite for `export_ready` is unspecified in the tool description.  
- **layout_ready** is a plausible missing component, but this remains untested without explicit confirmation.  
- Other components (e.g., `pdf_ready`, `preview_ready`) were not installed, so their role is indeterminate.  

**Applicability:**  
- This rule applies to workflows requiring `export_ready`, emphasizing the need to verify prerequisites before installation.  
- **Do not assume** dependencies are satisfied unless explicitly confirmed by inspection or tool documentation.  

**Note:** A single failure does not confirm or deny dependencies; further testing is required.

## Workflow
1. [reuse skill: runtime-glyph-font-text-installation | when: runtime_ready | provides: text_ready]  
2. [install_layout | when: layout_ready | provides: layout_ready]  
3. [install_export | when: export_ready | provides: export_ready]  

## Verification
- Confirm `text_ready` from the reused sequence and `layout_ready` are in `available_outputs`  
- Ensure no irreversible failures occurred during installation  

## Constraints / Guardrails
- Must use `runtime-glyph-font-text-installation` to achieve `text_ready` first  
- Must explicitly install `layout_ready` before `export_ready`  
- Cannot skip `layout_ready` without voiding the image  
- Cannot install non-sequential components (e.g., `pdf`) without voiding the image
