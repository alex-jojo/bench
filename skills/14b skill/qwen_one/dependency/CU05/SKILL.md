

### Reusable Skill: Component Installation Dependency Chain

**Rule:**  
To successfully install a target component (e.g., `export_ready`, `font_ready`), **all prerequisite components must be installed in a specific sequence** before the target. These prerequisites are inferred from trajectories where installing a component without prior dependencies caused irreversible failure (`missing_processing_prerequisite`). 

**Applicability:**  
- **Prerequisite Dependencies (Observed):**  
  - `export_ready` requires: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`.  
  - `pdf_ready` requires: `layout_ready`.  
  - `preview_ready` requires: `raster_ready`, `screen_ready`.  
  - `print_ready` requires: `raster_ready`.  
  - `screen_ready` requires: `raster_ready`.  
  - `layout_ready` requires: `font_ready`, `text_ready`, `glyph_ready`, `runtime_ready`.  
  - `raster_ready` requires: `font_ready`, `text_ready`, `glyph_ready`, `runtime_ready`.  

- **Action Strategy:**  
  1. **Start with `runtime_ready`** (required for most components).  
  2. Install `glyph_ready` and `font_ready` early (common prerequisites).  
  3. Install component-specific dependencies in order (e.g., `text_ready` → `layout_ready` → `pdf_ready` for `export_ready`).  
  4. **Avoid installing target components until all dependencies are met.**  

**Unresolved Cases:**  
- Some trajectories (e.g., `CU05-R01`) installed extra components (e.g., `text_ready`, `layout_ready`) beyond what was strictly required for the target (`export_ready`). This suggests **flexibility in installing non-critical components** as long as dependencies are satisfied.  
- Trajectories like `CU05-R16` (failed `preview_ready` attempt) show that installing `preview_ready` without `raster_ready` and `screen_ready` fails, but **no explicit rule defines the order of `raster_ready` and `screen_ready`** (both are prerequisites for `preview_ready`).  

**Counterexample Check:**  
- In `CU05-R02`, installing `export_ready` failed because `pdf_ready` and `layout_ready` were missing. This aligns with the rule that `export_ready` depends on `pdf_ready`, which in turn depends on `layout_ready`.  
- In `CU05-R12`, installing `preview_ready` failed due to missing `raster_ready`, confirming the dependency on `raster_ready`.  

**Preservation of Alternatives:**  
- If multiple valid sequences exist (e.g., `font_ready` and `text_ready` can be installed in either order), the skill allows flexibility as long as dependencies are met.  
- The rule does not explicitly enforce ordering between components with no stated dependencies (e.g., `font_ready` and `text_ready`).  

**Summary:**  
Install components in a dependency-ordered sequence, starting with `runtime_ready`, then `glyph_ready` and `font_ready`, followed by component-specific prerequisites. Submit only when all required outputs are ready. Failures occur when prerequisites are unmet, and work units are consumed regardless of success.