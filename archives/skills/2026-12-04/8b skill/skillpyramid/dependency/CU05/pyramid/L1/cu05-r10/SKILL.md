---
name: dependency-cu05-cu05-r10
description: |
  PDF Installation Prerequisites with Runtime Dependency
---

### Provisional Skill: PDF Installation Prerequisites with Runtime Dependency  
**Supported Rules:**  
- **Install PDF only after all required dependencies are met.**  
- **Missing prerequisites void the installation attempt.**  
- **Independent installations may be reordered, but dependencies must be resolved first.**  

**Observations:**  
- The trajectory shows `install_pdf` failed due to a `missing_processing_prerequisite` after installing `font_ready` and `glyph_ready`.  
- The starting stock included `runtime_ready`, but this was insufficient for PDF installation.  
- The failure indicates a dependency not satisfied by the installed components (`font`, `glyph`, `runtime`).  

**Unresolved Cases:**  
- **Untested possibility:** PDF may require additional components (e.g., `layout`, `text`, or `preview`) not installed in this case.  
- **Evidence rules out:** The presence of `font_ready`, `glyph_ready`, and `runtime_ready` alone was insufficient for PDF installation.  

**Alternative Explanations:**  
- The prerequisite could be a missing component (e.g., `layout_ready` or `text_ready`).  
- The order of installation might matter, even if dependencies are met.  
- The `runtime_ready` from starting stock might not fulfill the PDF-specific prerequisite.  

**Applicability:**  
This skill applies to cases where PDF installation fails due to unmet dependencies. It emphasizes verifying prerequisites before attempting installation, while preserving the possibility of other unresolved dependencies.

### Workflow
1. [reuse skill: runtime-installation | when: "runtime prerequisite" | provides: "runtime_ready"]]
2. Install `install_pdf` if all dependencies (font, glyph, runtime) are satisfied
3. Check for `missing_processing_prerequisite` after installation attempt

### Constraints / Guardrails
- Single-use installation: Installing runtime when already present voids the image
- Required before: `pdf_ready` installation
- No work unit cost for inspection, only for installation
- Must explicitly reference runtime-installation for prerequisite fulfillment
