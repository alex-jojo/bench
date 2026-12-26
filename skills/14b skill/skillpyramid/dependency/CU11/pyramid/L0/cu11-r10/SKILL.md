---
name: dependency-cu11-cu11-r10
description: |
  Provisional Skill: PDF Installation Dependency Chain
---

### Provisional Skill: PDF Installation Dependency Chain

**Observed Rule:**  
Installing `pdf_ready` requires prior completion of `layout_ready` and `raster_ready`, which were not installed in this trajectory. The attempt to install `pdf_ready` directly after `font_ready` and `glyph_ready` failed due to a missing prerequisite, confirming that PDF depends on components outside the initial `runtime_ready` and glyph/font installations.

**Applicability:**  
- **Confirmed Dependencies:** `pdf_ready` cannot be installed without first installing `layout_ready` and `raster_ready` (or their equivalents).  
- **Unresolved Cases:** The exact dependency hierarchy between `layout`, `raster`, and other components (e.g., `export`, `print`) is unspecified.  

**Evidence & Alternatives:**  
- The failure at step 4 rules out installing `pdf_ready` without its prerequisites.  
- Alternative explanations for the missing prerequisite include:  
  - `layout_ready` or `raster_ready` not being installed.  
  - A dependency on `runtime_ready` alone being insufficient for PDF.  

**Preserved Actions:**  
- Reuse `runtime_ready` from starting_stock.  
- Prioritize installing `layout` and `raster` before attempting `pdf`.  
- Avoid redundant installations of non-critical components (e.g., `font`, `glyph`).  

**Untested Possibility:**  
Whether `layout_ready` depends on `raster_ready` or vice versa remains unconfirmed.
