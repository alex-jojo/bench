---
name: dependency-cu11-cu11-r13
description: |
  Installs print_ready after ensuring runtime_ready is available via install-runtime, then submits.
---

### Provisional Skill:  
**Installs `print_ready` after delegating `runtime_ready` installation to `install-runtime`, then submits.**  

#### Supported Rules:  
1. **Prerequisite Enforcement**: Delegates `runtime_ready` installation to `install-runtime` before proceeding to `print_ready`.  
2. **Direct Installation Sufficiency**: `print_ready` alone enables submission, as confirmed by `publication_accepted`.  
3. **Independent Reordering**: Non-essential components (e.g., `font`, `glyph`) are optional but must not interfere with required workflows.  

### When to Use  
When `print_ready` is the target output and `runtime_ready` must be installed via `install-runtime` as a prerequisite.  

### Inputs / Expected Context  
- `runtime_ready` must be available or installable via `install-runtime`.  

### Workflow  
1. [reuse skill: install-runtime | when: install runtime | provides: runtime_ready]  
2. Use `install_print` to install the locked Print component.  
3. Confirm `print_ready` appears in `available_outputs`.  
4. Submit the work image for final validation.  

### Verification  
- Check `runtime_ready` and `print_ready` are in `available_outputs` before submission.  
- Confirm `publication_accepted` indicates successful submission.  

### Constraints / Guardrails  
- **Single-Use**: Installing `runtime_ready` or `print_ready` when already present voids the image.  
- **Prerequisite Order**: `runtime_ready` must be installed before `print_ready` to avoid irreversible failures.  
- **No Overlap**: This skill strictly handles `print_ready` and its dependencies; unrelated components (e.g., `font`, `layout`) are optional.  

### Output  
`print_ready` is produced, enabling submission via `submit_installation`.
