---
name: dependency-cu07-cu07-r14
description: |
  Provisional Skill: Print Installation Prerequisites
---

### Provisional Skill: Print Installation Prerequisites  
**Supported Rules:**  
- Install `print_ready` only after all its prerequisites are met.  
- Prerequisites for `print_ready` include components like `layout_ready`, `text_ready`, and possibly others not explicitly listed in the trajectory.  
- Installing a component with missing prerequisites voids the image and ends the order.  

**Observations:**  
- The trajectory failed at `install_print` due to a "missing_processing_prerequisite" error, indicating a dependency gap.  
- Available outputs before the failure included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready`.  
- The starting stock already had `runtime_ready`, but `install_runtime` was not executed.  

**Unresolved Cases:**  
- The exact missing prerequisite for `print_ready` is unspecified (e.g., `preview_ready`, `export_ready`, or an unlisted dependency).  
- The failure could stem from an untested possibility (e.g., `print_ready` requiring `preview_ready`) or a ruled-out case (e.g., missing `layout_ready`, though it was installed).  

**Alternative Explanations:**  
- The Print component might depend on a component not installed (e.g., `preview_ready` or `export_ready`).  
- The error could result from a prerequisite not explicitly listed in the tools (e.g., a system-level dependency).  

**Applicability:**  
This skill applies to workflows requiring `print_ready`, emphasizing the need to verify all dependencies before installation. The failure in this case highlights the risk of assuming prerequisites are met without explicit confirmation.

### Workflow
1. [reuse skill: runtime-glyph-installation | when: install print_ready | provides: runtime and glyph readiness]  
2. Confirm `runtime_ready` and `glyph_ready` are available from the reused sequence.  
3. Proceed to install `print_ready` only after verifying all other prerequisites (`layout_ready`, `text_ready`, etc.) are met.  

### Verification
- Confirm `runtime_ready` and `glyph_ready` are present via the reused sequence.  
- Ensure no irreversible failures occurred during the reused sequence.  
- Validate that `print_ready` installation can proceed with all prerequisites satisfied.  

### Constraints / Guardrails
- This sequence relies on the `runtime-glyph-installation` skill to ensure prerequisite order.  
- Missing prerequisites for `print_ready` (e.g., `preview_ready`, `export_ready`) will still cause failure.  
- Do not assume additional dependencies beyond explicitly listed requirements.
