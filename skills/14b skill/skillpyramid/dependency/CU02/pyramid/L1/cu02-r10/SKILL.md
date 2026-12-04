---
name: dependency-cu02-cu02-r10
description: |
  Provisional Skill: Dependency Recognition for PDF Installation (with core prerequisites)
---

### Provisional Skill: Dependency Recognition for PDF Installation (with core prerequisites)

**Observed Conditions**:  
- Installing `pdf_ready` failed with a "missing_processing_prerequisite" error after installing `glyph_ready` and `raster_ready`, despite `runtime_ready` being present in starting_stock.  
- The error occurred when attempting `install_pdf` directly, suggesting a dependency on uninstalled components beyond the core sequence.  

**Supported Rules**:  
1. **Prerequisite Dependency**: `install_pdf` requires the foundational runtime → glyph → font → text → layout sequence (now encapsulated in `core-installation-prerequisites`) plus additional components like `raster_ready`.  
2. **Installation Order Matters**: Installing components out of dependency order voids the image, even if prerequisites are later installed.  

**Untested Possibilities**:  
- Whether `layout_ready` (now part of the core sequence) or other components are sufficient for `pdf_ready` when combined with `raster_ready`.  
- If `install_pdf` could succeed with the core sequence installed first, followed by `raster` and then `pdf`.  

**Unresolved Cases**:  
- The exact dependencies for `pdf_ready` are not explicitly documented in the tool descriptions.  
- Whether partial dependencies (e.g., `raster_ready`) could satisfy `pdf_ready` if other prerequisites are met via the core sequence.  

**Alternative Explanations**:  
- The failure might stem from a missing dependency not listed in the available_outputs (e.g., a hidden prerequisite like `layout_ready` now covered by the core sequence).  
- The error could also result from resource exhaustion, but work_units (11 → 8) were sufficient for the attempted steps.  

**Preserved Inputs**:  
- `runtime_ready` is a valid starting state but insufficient for `pdf_ready` alone.  
- Independent installations (e.g., `glyph`, `raster`) do not interfere with `pdf_ready` unless dependencies are unmet.  

**Goal Scope**:  
- Prioritize installing the core sequence (`runtime` → `glyph` → `font` → `text` → `layout`) via `[reuse skill: core-installation-prerequisites | when: prerequisite chain | provides: foundational dependencies]` before attempting `install_pdf`.  
- Install `raster` and `pdf` in sequence after confirming core prerequisites are satisfied.  

## Workflow
1. [reuse skill: core-installation-prerequisites | when: prerequisite chain | provides: foundational dependencies]  
2. Install `install_raster` → produces `raster_ready`  
3. Install `install_pdf` → produces `pdf_ready`  

## Verification
Confirm `pdf_ready` is present in `available_outputs` along with all core sequence outputs (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`) and `raster_ready`.  

## Constraints / Guardrails
- Reusing `core-installation-prerequisites` ensures the foundational sequence is installed correctly  
- Installation order must follow the sequence strictly to avoid missing prerequisites  
- Independent installations (e.g., `install_raster` and `install_pdf`) may be reordered only if dependencies are satisfied  

## Output
`pdf_ready` installed successfully with all foundational dependencies (`runtime`, `glyph`, `font`, `text`, `layout`) and `raster` pre-installed via the core sequence.
