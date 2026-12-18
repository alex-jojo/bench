---
name: dependency-cu04-cu04-r20
description: |
  Skill: Text Installation Completion with Prerequisite Validation and Shared Prerequisites
---

### Skill: Text Installation Completion with Prerequisite Validation and Shared Prerequisites  
**Supported Rules:**  
1. **Install Only Required Components:** Install components explicitly needed for the `required_output` (e.g., `text_ready`). Avoid installing unrelated components like `raster` unless their prerequisites are confirmed.  
2. **Dependency Check Before Installation:** Verify that all prerequisites for a component are met before attempting installation. Missing prerequisites (e.g., `raster` requiring an unlisted dependency) can void the image and fail the task.  
3. **Submit Immediately After Completion:** Once the `required_output` (e.g., `text_ready`) is achieved, submit the installation to avoid unintended side effects from additional steps.  

**Observations:**  
- The trajectory successfully installed `glyph`, `font`, and `text` components, achieving the required `text_ready` output.  
- The failed attempt to install `raster` triggered a `missing_processing_prerequisite` error, voiding the image. This rules out the possibility that `raster` was necessary for the task.  
- The starting stock included `runtime_ready`, which was reused but not explicitly required for `text_ready`.  

**Unresolved Cases:**  
- The exact prerequisite for `raster` remains unspecified, leaving ambiguity about whether it could be valid in other contexts.  
- The sequence of installing `glyph` and `font` before `text` suggests a dependency chain, but no explicit rules link these components.  

**Alternative Explanations:**  
- The failure might stem from an unlisted dependency for `raster` (e.g., a missing component like `layout` or `preview`).  
- The task could have been completed earlier by submitting after `text_ready` was achieved, avoiding unnecessary steps.  

**Applicability:**  
This skill applies to tasks where the `required_output` is singular and non-overlapping with optional components. It emphasizes precision in installation steps to prevent irreversible failures.

### Workflow
1. [reuse skill: install-runtime-glyph | when: font_ready requires runtime and glyph | provides: runtime and glyph]
2. Install font_ready using install_font tool.
3. Install text_ready using install_text tool.

### Verification
Confirm runtime_ready, glyph_ready, font_ready, and text_ready are present in available_outputs.

### Constraints / Guardrails
- Must install runtime_ready and glyph_ready before font_ready (via shared skill).
- Installing font_ready without runtime/glyph or text_ready without font voids the image.
- Only install if all prerequisites are met to avoid voiding the image.

### Output
text_ready installed, ready for submission.
