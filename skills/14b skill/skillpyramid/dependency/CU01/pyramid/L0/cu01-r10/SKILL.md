---
name: dependency-cu01-cu01-r10
description: |
  Provisional Skill: PDF Installation Dependency on Layout Component
---

### Provisional Skill: PDF Installation Dependency on Layout Component

**Supported Rule**:  
The `install_pdf` tool requires the `layout_ready` component to be installed before attempting PDF installation. This is inferred from the failure of the PDF installation step (step 4) despite `glyph_ready` and `raster_ready` being present, indicating a missing prerequisite not covered by the installed components.

**Applicability**:  
- **Observed**: Installing `pdf_ready` failed with "missing_processing_prerequisite" after `glyph_ready` and `raster_ready` were installed, but `layout_ready` was not part of the available outputs.  
- **Implied Dependency**: The PDF component likely depends on `layout_ready` (or another untested component) as a prerequisite, which was not installed in this trajectory.  

**Unresolved Cases**:  
- **Untested Possibility**: The failure might instead depend on an uninstalled component like `font_ready` or `export_ready`, or a different order of installation (e.g., `layout` first).  
- **Evidence-Ruled-Out**: The failure was not due to insufficient work units, duplicate installation, or invalid action format (as per observations).  

**Actionable Insight**:  
To successfully install `pdf_ready`, ensure `layout_ready` (or other untested dependencies) is installed first. Reuse existing `runtime_ready` and avoid redundant installations.  

**Preserved Alternatives**:  
Other dependencies (e.g., `font`, `export`) or installation sequences may also resolve the prerequisite issue, but this trajectory confirms `layout_ready` is a critical missing link.
