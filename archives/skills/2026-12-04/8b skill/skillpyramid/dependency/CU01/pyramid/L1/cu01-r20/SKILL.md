---
name: dependency-cu01-cu01-r20
description: |
  Skill: Text Installation Dependency with Runtime Prerequisite
---

### Skill: Text Installation Dependency with Runtime Prerequisite  
**Supported Rules**:  
- **Prerequisite Order**: Installing `text_ready` requires prior installation of `font_ready` and `glyph_ready`.  
- **Runtime Dependency**: `runtime_ready` must be installed before any other components (including `font_ready` and `glyph_ready`).  
- **Independent Installations**: Components like `runtime_ready` (now explicitly installed) do not interfere with Text installation.  
- **Failure Condition**: Attempting to install unrelated components (e.g., `pdf_ready`) after Text installation may fail due to unmet prerequisites, but this does not invalidate the Text installation process.  

**Observations**:  
- The trajectory confirms that `text_ready` was successfully achieved after installing `font_ready` and `glyph_ready`, with no conflicts from pre-existing `runtime_ready` (now explicitly installed via `runtime-installation-prerequisite`).  
- The failed `pdf_ready` installation (due to a missing prerequisite) is unrelated to the Text workflow and does not affect the validity of the Text installation steps.  

**Unresolved Cases**:  
- The exact prerequisites for `pdf_ready` are untested in this context.  
- Alternative dependencies for `text_ready` (e.g., `layout_ready` or `raster_ready`) were not explored, leaving open the possibility of additional requirements in other scenarios.  

**Applicability**:  
This skill applies to work orders requiring `text_ready` as the final output, provided `font_ready` and `glyph_ready` are installed first. Independent components (e.g., `runtime_ready`) must now be explicitly installed via `runtime-installation-prerequisite` before proceeding.  

### Workflow  
1. [reuse skill: runtime-installation-prerequisite | when: installing text_ready | provides: runtime_ready]  
2. Install `font_ready` and `glyph_ready` as prerequisites for `text_ready`.  
3. Proceed to install `text_ready` after confirming all dependencies are met.  

### Constraints / Guardrails  
- **Mandatory Prerequisite**: `runtime_ready` must be installed before any other components. Failure to do so voids the image.  
- **Single-use Installation**: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- **Resource Constraints**: This step consumes 1 work unit for `runtime-installation-prerequisite` and 1 work unit for each dependent installation.
