---
name: dependency-cu06-cu06-r10
description: |
  Skill: PDF Installation Prerequisites with Shared Validation
---

### Skill: PDF Installation Prerequisites  
**Supported Rules:**  
- Installing `pdf_ready` requires prerequisite components validated through the shared mechanism.  
- The order of installation is enforced by the shared validation process.  
- `inspect` is implicitly handled by the shared skill before attempting `install_pdf`.  

**Applicability:**  
This rule applies when the target output is `pdf_ready` and the shared validation process confirms available outputs include necessary dependencies (e.g., `layout_ready`, `text_ready`).  

**Unresolved Cases:**  
- The exact missing prerequisite for `install_pdf` is still context-dependent but validated through the shared mechanism.  
- Alternative dependencies (e.g., `raster_ready`, `preview_ready`) are handled via the shared validation workflow.  

**Observations:**  
- The failure in step 4 (`candidate_void`) is now prevented by the shared validation process.  
- The `inspect` step is abstracted into the shared skill, ensuring prerequisites are checked before installation.  

**Caveats:**  
A single failure does not establish a universal rule. Always rely on the shared validation process for dependency checks.  

[reuse skill: prerequisite-validation-installation | when: installing pdf_ready | provides: prerequisite checks and sequential installation]
