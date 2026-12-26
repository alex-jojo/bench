

### Reusable Skill for Component Installation

**Rule**:  
To deliver a workstation with a specific component ready (e.g., `export_ready`, `font_ready`), **install `runtime_ready` first** (if not already present in the starting stock). Then install prerequisite components in a sequence that ensures all dependencies are met before installing the target component. Submit once the target component is ready.

**Applicability**:  
- **Runtime is a universal prerequisite**: Every successful installation in the trajectories begins with installing `runtime_ready` (if not already present).  
- **Component-specific dependencies**:  
  - `export_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready`.  
  - `preview_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `screen_ready`.  
  - `print_ready` requires `runtime_ready`, `glyph_ready`, and `raster_ready`.  
  - `raster_ready` requires `runtime_ready` and `glyph_ready`.  
  - `screen_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`.  
  - `text_ready` requires `runtime_ready` and `glyph_ready`.  
  - `font_ready` requires `runtime_ready` and `glyph_ready`.  
  - `layout_ready` requires `runtime_ready`, `glyph_ready`, and `font_ready`.  

**Unresolved Cases**:  
- The exact dependency graph for components like `glyph_ready`, `pdf_ready`, or `screen_ready` is inferred from successful trajectories but not explicitly documented. For example, `pdf_ready` might depend on `layout_ready`, but this is not confirmed by counterexamples.  
- Some components (e.g., `glyph_ready`) are installed directly after `runtime_ready` in some cases, but others (e.g., `font_ready`) require `glyph_ready` first. This suggests a partial order but no strict hierarchy beyond `runtime_ready`.

**Action Plan**:  
1. Use `inspect` to confirm starting stock and existing outputs.  
2. Install `runtime_ready` if missing.  
3. Install prerequisites in the correct order (e.g., `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` for `export_ready`).  
4. Install the target component once all prerequisites are met.  
5. Submit using `submit_installation` when the required output is ready.  

**Failure Handling**:  
- Installing a component without its prerequisites (e.g., `export_ready` before `pdf_ready`) causes irreversible failure. Use `inspect` to diagnose missing dependencies.  

This skill minimizes calls by reusing existing outputs and adhering to dependencies, ensuring submission only when all required outputs are ready.