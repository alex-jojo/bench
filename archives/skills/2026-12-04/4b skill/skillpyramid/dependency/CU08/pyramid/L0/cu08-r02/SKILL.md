---
name: dependency-cu08-cu08-r02
description: |
  **Skill:**
---

**Skill:**  
The trajectory demonstrates that installing the `export_ready` component fails when its prerequisites are unmet, as evidenced by the `candidate_void` outcome during the `install_export` attempt. The observations confirm that the required prerequisites for `export_ready` were not installed prior to the attempt, leading to the voided installation.  

**Supported Rules:**  
- **Prerequisite Check:** Installing a component (e.g., `export_ready`) requires all dependencies to be already installed. Failure to meet this condition voids the installation.  
- **Single-Use Installation:** Installing a component that is already ready or lacks prerequisites permanently voids the image.  

**Un-tested Possibility:**  
Could `export_ready` be installed without prior prerequisites? The evidence rules this out, as the system explicitly voided the installation due to missing prerequisites.  

**Alternative Explanations:**  
The failure could also stem from insufficient work units or misordered installations, but the `candidate_void` status directly attributes the issue to unmet prerequisites. The trajectory does not confirm whether other components (e.g., `layout_ready`, `pdf_ready`) were omitted as prerequisites.  

**Resolution:**  
To succeed, the `export_ready` installation must precede the installation of all required dependencies (e.g., `layout_ready`, `pdf_ready`) to avoid voiding the image.
