---
name: dependency-cu05-cu05-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that installing components in the sequence **runtime → glyph → font → text** is necessary to achieve **text_ready**, as each subsequent installation depends on prior ones being ready. The system enforces single-use installations, meaning reordering or skipping components voids the image.  

**Observed Conditions:**  
- **Installed components** are tracked in `available_outputs`, with each step confirming the success of the prior installation.  
- **text_ready** is only achieved after installing the **Text component** (step 4), which is the final required output.  
- **Submission** (step 5) occurs only when all requested outputs are ready, validating the sequence.  

**Tested vs. Untested Possibilities:**  
- **Ruled out:** Installing **text_ready** before **font_ready** or **glyph_ready** would fail, as the system enforces dependency chains (e.g., "font_ready" is required for "text_ready").  
- **Untested:** Reordering components (e.g., installing **font** before **glyph**) might still work if dependencies are met, but the trajectory does not explore this.  

**Alternative Explanations:**  
- The **runtime_ready** component may be a prerequisite for other tools, but its installation is not explicitly tied to the final output.  
- The **work_units** decrease with each installation, but the system allows submission even with remaining units, as long as required outputs are ready.  

**Supported Rules:**  
1. Components must be installed in a sequence that satisfies dependencies (e.g., **font** before **text**).  
2. Submission is valid only when all required outputs are ready, regardless of remaining work units.  
3. Single-use installations void the image if prerequisites are missing.  

**Unresolved Cases:**  
- Whether **runtime_ready** is a hidden dependency for other components (e.g., **pdf_ready** or **export_ready**) is not tested in this trajectory.  
- The role of **base_worksheets** or **release_candidates** in component availability remains unexplored.
