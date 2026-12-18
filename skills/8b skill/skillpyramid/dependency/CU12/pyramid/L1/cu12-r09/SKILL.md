---
name: dependency-cu12-cu12-r09
description: |
  Provisional Skill: PDF Installation with Glyph Prerequisite
---

### Provisional Skill: PDF Installation with Glyph Prerequisite  
**Purpose**  
Installs the `pdf_ready` output after ensuring the foundational `glyph_ready` prerequisite is met, supporting workflows requiring glyph-based rendering as a foundational step.

**When to Use**  
When `pdf_ready` is the final required output and glyph installation is a prerequisite for the task, even if not directly dependent on PDF.  

**Inputs / Expected Context**  
- `runtime_ready` must be installed first (as inferred from dependency chains).  
- `glyph_ready` must be available via reuse or prior installation.  

**Workflow**  
1. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]  
2. Use `inspect` to confirm `runtime_ready` is available.  
3. Execute `install_pdf` to produce `pdf_ready`.  

**Verification**  
Check `available_outputs` for `glyph_ready` and `pdf_ready` after installation.  

**Constraints / Guardrails**  
- Installing `pdf_ready` without `glyph_ready` or `runtime_ready` voids the image.  
- This skill assumes `install-glyph` is valid for the current context; verify prerequisite compatibility.  

**Output**  
`pdf_ready` for use as the final deliverable, with `glyph_ready` as a foundational prerequisite.
