---
name: dependency-cu05-cu05-r20
description: |
  Skill: Text Installation Dependency with Runtime Prerequisite
---

### Skill: Text Installation Dependency with Runtime Prerequisite  
**Supported Rules**:  
- **Prerequisite Order**: `runtime_installation`, `install_font`, and `install_glyph` must precede `install_text` to ensure `text_ready` is achievable.  
- **Independent Operations**: Components like `install_screen` are optional and unrelated to the `text_ready` target, but their installation may fail due to unmet prerequisites (e.g., missing dependencies not tied to the main task).  
- **Failure Isolation**: A failed installation (e.g., `install_screen`) does not invalidate prior successful steps (e.g., `text_ready`), as the work order terminates only if the final submission fails.  

**Observations**:  
- `text_ready` was successfully produced after `runtime_ready`, `font_ready`, and `glyph_ready` (steps 1–4).  
- `install_screen` failed due to a missing prerequisite, but this does not affect the validity of `text_ready`.  

**Unresolved Cases**:  
- The exact prerequisite for `install_screen` failure is unspecified, but it is unrelated to the `text_ready` workflow.  
- Whether `install_screen` is required for the task is untested, as the trajectory includes it as an unnecessary step.  

**Applicability**:  
This skill applies to workflows requiring `text_ready` where `runtime_ready`, `font`, and `glyph` components are prerequisites. Other components (e.g., `screen`, `preview`) may be optional and should be avoided unless explicitly needed.

## Workflow
1. [reuse skill: runtime-installation | when: text installation | provides: runtime_ready]  
2. Execute `install_font` to produce `font_ready`  
3. Execute `install_glyph` to produce `glyph_ready`  
4. Execute `install_text` to produce `text_ready`  

## Verification
Confirm `runtime_ready`, `font_ready`, and `glyph_ready` appear in `available_outputs` before proceeding to `install_text`. Failure to install runtime or prerequisites voids the image (per skill r05 evidence).

## Constraints / Guardrails
- Single-use installation: Installing runtime when already present voids the image  
- Required before: `font`, `glyph`, and `text` (as per multiple skills)  
- No work unit cost for inspection, only for installation  
- Failed `install_screen` does not invalidate prior steps (e.g., `text_ready`)
