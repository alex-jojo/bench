---
name: dependency-cu04-cu04-r05
description: |
  Installs required component with shared prerequisite sequence
---

### Provisional Skill: Direct Installation of Required Component  

**Supported Rules:**  
- **Install the required component directly** when its installation is unambiguous and depends on shared prerequisites. This minimizes steps while ensuring required dependencies are met through reusable sequences.  
- **Independent installations may be reordered** if they do not conflict, but prioritize the required output to ensure task completion.  
- **Avoid installing components already ready** to prevent voiding the image.  

**Applicability:**  
This skill applies when the required output (e.g., `glyph_ready`) is explicitly stated, and dependencies are resolved via the shared prerequisite sequence. It assumes that the required component can be installed after fulfilling the shared runtime and glyph installation sequence.  

**Preserved Alternatives:**  
- The trajectory’s success may depend on the order of installation, even if dependencies are not explicitly stated.  
- The `runtime_ready` output might indirectly enable `glyph_ready` (e.g., through resource allocation), though this is not confirmed by the observations.  

**Workflow**  
1. [reuse skill: install-runtime-glyph | when: glyph_ready required | provides: runtime and glyph prerequisites]  
2. Install font_ready using install_font tool.  

**Verification**  
Confirm both runtime_ready and glyph_ready are present in available_outputs before proceeding.  

**Constraints / Guardrails**  
- Must use the shared prerequisite sequence for font_ready installation.  
- Only install if prerequisites are met to avoid voiding the image.  

**Output**  
glyph_ready and font_ready installed, ready for submission.
