---
name: dependency-cu04-cu04-r14
description: |
  Provisional Skill: Print Installation Requires Raster Component
---

### Provisional Skill: Print Installation Requires Raster Component  
**Observations:**  
- The trajectory shows that `install_print` failed with a `missing_processing_prerequisite` error after installing `screen`, `text`, `layout`, and `preview`.  
- At the time of attempting `install_print`, the available outputs included `font_ready`, `glyph_ready`, `layout_ready`, `preview_ready`, `runtime_ready`, `screen_ready`, and `text_ready` but **not** `raster_ready`.  
- The failure rules out the possibility that `print_ready` could be installed without `raster_ready`, as the prerequisite was explicitly missing.  

**Unresolved Cases:**  
- While the evidence strongly suggests `raster_ready` is a prerequisite for `print_ready`, no explicit dependency rule is defined in the provided context. Alternative explanations (e.g., missing `export_ready` or `pdf_ready`) are **ruled out** by the available outputs at the time of failure.  
- The skill does **not** establish an "always" rule; future cases may require additional components (e.g., `layout_ready` or `text_ready`) for `print_ready`.  

**Applicability:**  
- This rule applies when `print_ready` is the required output and `raster_ready` is not yet installed.  
- Independent installations (e.g., `install_export`, `install_font`) may proceed in parallel, but `raster_ready` must be installed before `print_ready`.  

**Actionable Guidance:**  
Install `raster_ready` prior to `print_ready` to avoid prerequisite failures.
