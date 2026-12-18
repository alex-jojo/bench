---
name: dependency-cu04-cu04-r12
description: |
  Skill: Preview Installation Prerequisites with Runtime/Glyph Preparations
---

### Skill: Preview Installation Prerequisites with Runtime/Glyph Preparations  
**Supported Rules**:  
- **Dependency Check**: Installing `preview_ready` requires all listed prerequisites (e.g., `layout_ready`, `text_ready`, or others) to be installed and available.  
- **Shared Prerequisite**: Before installing `font_ready`, ensure `runtime_ready` and `glyph_ready` are installed via [reuse skill: install-runtime-glyph | when: font_ready installation required | provides: runtime and glyph prerequisites].  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image, ending the order.  
- **Resource Management**: Each installation consumes work units; ensure sufficient units before attempting critical steps.  

**Applicability**:  
- This rule applies when the target output is `preview_ready` and the available outputs include components like `text_ready`, `font_ready`, or `glyph_ready` but not `preview_ready`.  
- It is relevant when the `install_preview` tool fails due to a `missing_processing_prerequisite` error.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisite for `preview_ready` (e.g., `layout_ready`, `export_ready`, or another component) is not confirmed. The evidence shows that `text_ready` and `runtime_ready` were present but insufficient.  
- **Alternative Explanation**: The failure could stem from a missing dependency not listed in the available outputs (e.g., a non-mentioned component or a version mismatch).  

**Observations**:  
- The trajectory shows `install_preview` failed after installing `text_ready`, `font_ready`, and `glyph_ready`, indicating these alone are insufficient.  
- The `runtime_ready` component (from starting stock) was present but did not resolve the prerequisite gap.  

**Action Guidance**:  
- Inspect available outputs (`inspect`) before installing `preview_ready` to confirm all required dependencies are met.  
- Avoid installing `preview_ready` without verifying its prerequisites, as this risks voiding the image.  

**Note**: This skill does not establish a universal rule for all cases. The failure in this instance may involve unobserved dependencies or system-specific constraints.

### Workflow
1. [reuse skill: install-runtime-glyph | when: font_ready installation required | provides: runtime and glyph prerequisites]  
2. Install text_ready using install_text tool.  
3. Install font_ready using install_font tool.  
4. Attempt to install preview_ready using install_preview tool.  

### Verification
Confirm `runtime_ready`, `glyph_ready`, and `font_ready` are present in available_outputs before proceeding to `preview_ready`.  

### Constraints / Guardrails
- Must install `runtime_ready` and `glyph_ready` via the shared skill before installing `font_ready`.  
- Installing `font_ready` without the shared prerequisites voids the image.  
- Only install `preview_ready` after confirming all dependencies are met.  

### Output
Preview installation prerequisites satisfied, ready to proceed with `preview_ready` installation.
