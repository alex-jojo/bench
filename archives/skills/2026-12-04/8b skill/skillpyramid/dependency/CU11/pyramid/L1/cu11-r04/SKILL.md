---
name: dependency-cu11-cu11-r04
description: |
  Provisional Skill: PDF Installation Prerequisites with Runtime Dependency
---

### Provisional Skill: PDF Installation Prerequisites with Runtime Dependency  
**Supported Rules:**  
- Installing the PDF component requires unobserved prerequisites that were not fulfilled in this case.  
- The failure of `install_pdf` (due to `missing_processing_prerequisite`) rules out the possibility of installing PDF without additional components or dependencies.  

**Applicability:**  
This rule applies to any instance where PDF installation is attempted but fails with a prerequisite error. It does not apply to the Font installation task, which succeeded without such issues.  

**Unresolved Cases:**  
- The specific prerequisites for PDF are not identified in this trajectory.  
- The interaction between PDF and other components (e.g., Layout, Export, or Runtime) remains untested.  

**Observations:**  
- The trajectory confirms that `install_pdf` failed after successfully installing Font, Glyph, and Text.  
- The failure does not invalidate prior steps (Font installation was completed).  
- No evidence exists to suggest PDF depends on components already installed (e.g., `runtime_ready`).  

**Alternative Explanations:**  
1. PDF may require a missing component (e.g., `layout_ready` or `export_ready`) not installed in this case.  
2. The failure could stem from a system-wide constraint (e.g., insufficient work units or resource limits) unrelated to prerequisites.  

**Note:** This skill does not establish an "always" or "never" rule for PDF installation. It highlights the need to verify prerequisites before attempting PDF installation in future tasks.

### Workflow
1. [reuse skill: install-runtime | when: before installing PDF | provides: runtime readiness]
2. Use the `install_pdf` tool to install the locked PDF component on the work image.
3. Confirm `pdf_ready` is added to `available_outputs` via inspection.
