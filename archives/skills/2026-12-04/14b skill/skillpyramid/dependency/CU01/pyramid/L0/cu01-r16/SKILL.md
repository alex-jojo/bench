---
name: dependency-cu01-cu01-r16
description: |
  Provisional Skill: Raster Installation Prerequisites
---

### Provisional Skill: Raster Installation Prerequisites

**Observed Rule:**  
Installing the `raster_ready` component requires prior installation of `glyph_ready`, `font_ready`, and `text_ready` in sequence, as these were installed before `raster_ready` in the trajectory without causing voids. However, the trajectory's failure when attempting `install_pdf` indicates that **PDF installation depends on untested prerequisites** not satisfied by the current `available_outputs` (`font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, `screen_ready`, `text_ready`).

**Evidence:**  
- The trajectory successfully installed `glyph`, `font`, and `text` before `raster`, suggesting these may be **implicit prerequisites** for `raster`.  
- The attempt to install `pdf` failed due to `missing_processing_prerequisite`, but the specific missing dependency (e.g., `layout_ready`, `export_ready`, or another component) is **untested** and **not ruled out** by the evidence.  

**Unresolved Cases:**  
- The exact dependency chain for `pdf` is unknown.  
- The trajectory’s goal (`raster_ready`) was achieved, but the failure to install `pdf` does not confirm or deny whether `pdf` depends on `raster` or other components.  

**Preserved Alternatives:**  
- The `pdf` failure might stem from missing components like `layout` or `export`, or from an invalid installation order.  
- The observed sequence (`glyph → font → text → raster`) may not be universally required for `raster`, as dependencies are not explicitly documented.  

**Action Guidance:**  
Reuse completed outputs (`font`, `glyph`, `text`) when installing `raster`. Avoid installing components (e.g., `pdf`) without verifying their prerequisites via `inspect` first.
