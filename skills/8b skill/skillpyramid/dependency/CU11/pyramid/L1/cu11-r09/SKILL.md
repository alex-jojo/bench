---
name: dependency-cu11-cu11-r09
description: |
  Sequential Component Installation for PDF Readiness with Runtime Reuse
---

### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules**:  
1. **Prerequisite Chain**: To achieve `pdf_ready`, install components in the order `runtime`, `glyph`, `font`, `layout`, and `pdf`. This sequence aligns with the observed trajectory where each step added a new component without voiding the image.  
2. **Independent Reordering**: While the observed trajectory uses a specific order, the rules permit reordering **independent** installations (e.g., `font` and `glyph` could be swapped if dependencies allow).  
3. **Submission Condition**: Submit only after all required outputs (`pdf_ready`) are explicitly produced and no prerequisites are missing.  

**Observations**:  
- The trajectory successfully installs `pdf_ready` by sequentially adding components, with each step increasing `available_outputs` without irreversible failure.  
- The final submission was accepted, confirming that the required output was achieved.  

**Unresolved Cases**:  
- **Dependency Ambiguity**: The observed order may reflect implicit dependencies (e.g., `layout` requiring `font`), but the rules do not explicitly define such relationships. Other orders could work if dependencies are satisfied.  
- **Work Unit Management**: The trajectory used 5 work units (initial 11 → 6 remaining), but optimal usage (e.g., parallelizing independent installs) is untested.  

**Caveats**:  
- A single successful trajectory does not validate all possible orderings.  
- Prerequisite checks (e.g., `pdf` requiring `layout`) are inferred but not explicitly stated in the context.  

**Workflow Revisions**:  
- Delegated `runtime` installation to `install-runtime` skill to extract shared prerequisite.  

[reuse skill: install-runtime | when: "runtime prerequisite" | provides: "runtime_ready"]  

**Inputs / Expected Context**  
- `runtime_ready` must be explicitly installed via `install-runtime` before proceeding.  

### Purpose  
Provide sequential installation for `pdf_ready` by leveraging shared `runtime_ready` installation and task-specific component dependencies.  

### When to Use  
For workflows requiring `pdf_ready` with the observed component installation sequence, assuming `runtime_ready` is already satisfied via `install-runtime`.  

### Workflow  
1. [reuse skill: install-runtime | when: "runtime prerequisite" | provides: "runtime_ready"]  
2. Install `glyph_ready` using `install_glyph` tool.  
3. Install `font_ready` using `install_font` tool.  
4. Install `layout_ready` using `install_layout` tool.  
5. Install `pdf_ready` using `install_pdf` tool.  
6. Submit installation when all required outputs are available.  

### Verification  
- Confirm `runtime_ready` is present via inspection (from `install-runtime`).  
- Validate `glyph_ready`, `font_ready`, `layout_ready`, and `pdf_ready` appear in `available_outputs` after installation.  

### Constraints / Guardrails  
- **Single-Use:** Installing components when prerequisites are missing voids the image.  
- **Runtime Dependency:** `runtime_ready` must be installed via `install-runtime` before proceeding.  
- **No Overlap:** This skill strictly handles `pdf_ready` workflow; does not include dependencies on other components.  

### Output  
`pdf_ready` is produced, enabling downstream workflows that depend on PDF readiness.
