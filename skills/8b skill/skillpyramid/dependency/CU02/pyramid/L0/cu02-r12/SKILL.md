---
name: dependency-cu02-cu02-r12
description: |
  Provisional Skill: Preview Installation Dependency
---

### Provisional Skill: Preview Installation Dependency

**Supported Rules:**  
- **Preview Installation Prerequisite:** The `install_preview` tool requires at least one additional component (e.g., `layout_ready`, `text_ready`, or others) to be installed before execution. This is inferred from the failure of `install_preview` in the trajectory, which occurred despite prior installations of `font_ready`, `glyph_ready`, `text_ready`, and `runtime_ready`.  
- **Component Reuse:** Reuse existing outputs (e.g., `runtime_ready` from starting_stock) to avoid redundant installations.  

**Applicability:**  
- This rule applies when the target output is `preview_ready` and the trajectory includes an attempt to install `preview_ready` after installing `font`, `glyph`, and `text` components.  
- It is relevant in cases where the required output depends on untested prerequisites not explicitly listed in the tool descriptions.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisite for `preview_ready` (e.g., `layout_ready`, `pdf_ready`, or another component) is unknown. The failure could stem from a missing dependency not yet identified.  
- **Evidence Rules Out:** The trajectory confirms that installing `preview_ready` without additional components (beyond `font`, `glyph`, `text`, and `runtime`) results in a `missing_processing_prerequisite` error.  

**Preserved Alternatives:**  
- The failure might be due to a missing component (e.g., `layout_ready`) or an unlisted dependency (e.g., a system-level requirement).  
- The `install_preview` tool may require a specific sequence or combination of components not observed in this instance.  

**Action Guidance:**  
- Before attempting `install_preview`, verify the presence of all potential prerequisites (e.g., `layout_ready`, `text_ready`, or others) via `inspect`.  
- Avoid installing `preview_ready` unless the prerequisite is confirmed.  

This skill emphasizes the need to validate dependencies explicitly, as the current tool descriptions do not specify all required inputs for `preview_ready`.
