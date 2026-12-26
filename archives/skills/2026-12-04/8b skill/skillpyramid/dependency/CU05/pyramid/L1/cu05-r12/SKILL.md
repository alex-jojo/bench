---
name: dependency-cu05-cu05-r12
description: |
  Skill: Dependency Verification for Preview Installation with Runtime Prerequisite
---

### Skill: Dependency Verification for Preview Installation with Runtime Prerequisite  
**Supported Rules:**  
- **Prerequisite Check:** Install Preview only after confirming all required components (e.g., Layout, Text, Font, or others) are present in `available_outputs`.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image and ends the order.  
- **Independent Reordering:** Legal installations can be reordered, but dependencies must be resolved before final steps.  

**Observations:**  
- The trajectory failed at `install_preview` due to a `missing_processing_prerequisite` error.  
- Before this step, `available_outputs` included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` but **not** `layout_ready` or other potential dependencies (e.g., `export_ready`, `raster_ready`).  
- The starting stock provided `runtime_ready`, but no explicit dependency list exists for `preview_ready`.  

**Unresolved Cases:**  
- **Untested Possibility:** Preview might require components not installed (e.g., `layout_ready`, `export_ready`, or `screen_ready`), but the evidence does not specify which.  
- **Alternative Explanation:** The failure could stem from an unlisted prerequisite or a misordered installation sequence.  

**Applicability:**  
This skill applies to workflows requiring `preview_ready` as a final output. It emphasizes verifying dependencies before installation, avoiding irreversible failures.  

**Caveat:** A single failure does not confirm or deny all potential prerequisites; further testing with varied component orders is required.

[reuse skill: runtime-installation | when: install runtime | provides: runtime_ready]

### Workflow
1. [reuse skill: runtime-installation | when: install runtime | provides: runtime_ready]  
2. Confirm `runtime_ready` is in `available_outputs`  
3. Verify required components (e.g., Layout, Text, Font) are present in `available_outputs` before proceeding to `install_preview`  

### Verification
Confirm `runtime_ready` appears in `available_outputs` after installation. Ensure all other dependencies (e.g., `layout_ready`, `text_ready`) are present before attempting `install_preview`. Failure to meet prerequisites voids the image (per skill r05 evidence).

### Constraints / Guardrails
- Single-use installation: Installing runtime when already present voids the image  
- Required before: `preview_ready` and other dependent components  
- No work unit cost for inspection, only for installation
