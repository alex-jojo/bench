---
name: dependency-cu04-cu04-r18
description: |
  Skill: Screen Installation Dependency with Reused Prerequisites
---

### Skill: Screen Installation Dependency  
**Supported Rules**:  
- **Screen Installation Prerequisites**: The `install_screen` tool requires `runtime_ready` and `glyph_ready`, which are now ensured via a reusable sequence from `install-runtime-glyph`.  
- **Independent Legal Installations**: Once prerequisites are met, `install_screen` can be executed independently of other components (e.g., `pdf_ready` is unrelated to the task).  

**Observations**:  
- The trajectory confirms that `install_screen` succeeds when `runtime_ready` and `glyph_ready` are available (steps 1–3).  
- The failure of `install_pdf` (step 4) does not affect the validity of `screen_ready` and is an untested possibility unrelated to the task’s required output.  

**Unresolved Cases**:  
- The evidence does not rule out potential dependencies on other components (e.g., `layout_ready` or `text_ready`) for `install_screen`, though none were observed in this instance.  
- A single success does not confirm an "always" rule; further testing would validate if additional prerequisites exist.  

**Applicability**:  
This skill applies to workflows requiring `screen_ready` where `runtime_ready` and `glyph_ready` are available. Avoid installing unrelated components (e.g., `pdf_ready`) unless explicitly needed.

### Workflow
1. [reuse skill: install-runtime-glyph | when: runtime and glyph needed | provides: runtime_ready and glyph_ready]
2. Install screen using install_screen tool.

### Constraints / Guardrails
- Must ensure `runtime_ready` and `glyph_ready` are installed via the shared sequence before attempting `install_screen`.
- Installing `install_screen` without both prerequisites voids the image.
- Only install if both prerequisites are met to avoid voiding the image.
