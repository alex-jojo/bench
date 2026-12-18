---
name: dependency-cu04-cu04-r10
description: |
  Provisional Skill: PDF Installation Prerequisites with Shared Runtime/Glyph Setup
---

### Provisional Skill: PDF Installation Prerequisites with Shared Runtime/Glyph Setup  
**Supported Rules:**  
1. **Shared Prerequisite Setup:** Before installing `pdf_ready`, ensure runtime and glyph components are installed via [reuse skill: install-runtime-glyph | when: font_ready prerequisites | provides: runtime_ready and glyph_ready].  
2. **Dependency Check:** Installing `pdf_ready` requires verifying the presence of additional components like `layout_ready` or `text_ready` (explicitly or implicitly).  
3. **Order of Operations:** Independent installations may be reordered, but critical dependencies (including shared runtime/glyph) must be resolved before attempting PDF installation.  

**Unresolved Cases:**  
- The exact prerequisites for `pdf_ready` remain ambiguous, potentially requiring `layout_ready` or `text_ready` in addition to the shared runtime/glyph components.  
- The failure could stem from unobserved dependencies not included in the available outputs (`glyph_ready`, `runtime_ready`, `screen_ready`).  

**Alternative Explanations:**  
- The `pdf_ready` installation might require a prerequisite not listed in the available outputs (e.g., `layout_ready` or `text_ready`).  
- The failure could be due to a system-wide constraint (e.g., insufficient work units) rather than missing components.  

**Applicability:** This skill applies to workflows requiring `pdf_ready` where shared runtime/glyph setup and other dependencies must be explicitly validated before installation.  

### Workflow
1. [reuse skill: install-runtime-glyph | when: font_ready prerequisites | provides: runtime_ready and glyph_ready]  
2. Verify `layout_ready` or `text_ready` is available (if required).  
3. Attempt `install_pdf` only after all prerequisites are confirmed.  

### Verification
Confirm `runtime_ready`, `glyph_ready`, and any required additional components (e.g., `layout_ready`) are present in available_outputs.  

### Constraints / Guardrails
- Must install runtime and glyph via the shared skill before proceeding.  
- Installing PDF without resolving all dependencies voids the image.  
- Only install if all prerequisites (shared and specific) are met.
