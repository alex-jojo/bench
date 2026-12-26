

```markdown
# Skill: Component Installation Workflow for CU08

**Application Procedure:**

1. **Inspect Initial State**  
   Use `inspect` to confirm `starting_stock` and available outputs. Identify required_output (e.g., `export_ready`, `font_ready`, etc.) and determine if any prerequisites are already satisfied.

2. **Install Required Components in Order**  
   Follow the dependency chain for the target output:  
   - **`export_ready`**: Requires `layout_ready`, `raster_ready`, and `screen_ready` (untested, but inferred from failures).  
   - **`font_ready`**: Requires `runtime_ready` and `glyph_ready` (confirmed in trajectory).  
   - **`glyph_ready`**: Requires `runtime_ready` (confirmed in trajectory).  
   - **`layout_ready`**: Requires `glyph_ready`, `font_ready`, and `text_ready` (confirmed in trajectory).  
   - **`preview_ready`**: Requires `layout_ready` (confirmed in trajectory).  
   - **`print_ready`**: Requires `layout_ready`, `raster_ready`, and `screen_ready` (untested, but inferred from failures).  
   - **`raster_ready`**: Requires `layout_ready` (untested, but trajectory shows `layout` installed before `raster`).  
   - **`screen_ready`**: Requires `layout_ready`, `font_ready`, and `glyph_ready` (untested, but trajectory shows `layout` installed before `screen`).  
   - **`text_ready`**: Requires `runtime_ready`, `glyph_ready`, and `font_ready` (confirmed in trajectory).  

3. **Submit Immediately After Target Output is Ready**  
   Use `submit_installation` as soon as the required_output is in `available_outputs` to avoid unnecessary steps that may void the image.

---

**Conditional Rules:**

- **Dependency Resolution**  
  - If installing a component fails with `missing_processing_prerequisite`, inspect available outputs to identify missing dependencies (e.g., `layout_ready`, `raster_ready`, or `screen_ready` for `export_ready` or `print_ready`).  
  - Do not assume dependencies not explicitly tested in the trajectory (e.g., `export_ready` may require `layout_ready` but not `font_ready`).  

- **Resource Optimization**  
  - Avoid installing components not required for the target output (e.g., skip `install_pdf` if `export_ready` is the goal).  
  - Reuse `runtime_ready` from `starting_stock` where applicable.  

- **Irreversible Actions**  
  - Installing a component twice or installing with missing prerequisites voids the image. Always inspect before installing.  
  - Submit only when all required outputs are confirmed to avoid invalid actions.  

- **Order of Installation**  
  - Install components in the sequence implied by successful trajectories (e.g., `runtime` → `glyph` → `font` → `text` → `layout` for `layout_ready`).  
  - Reordering components (e.g., `font` before `glyph`) is allowed if no dependencies are violated.  

---

**Unresolved Cases:**

- **Dependency Ambiguity**  
  - The exact prerequisites for `export_ready`, `print_ready`, `preview_ready`, and `screen_ready` are not fully specified. For example:  
    - `export_ready` may require `layout_ready` and `raster_ready`, but this is inferred from failure cases.  
    - `print_ready` may require `layout_ready`, `raster_ready`, and `screen_ready`, but this is untested.  

- **Alternative Paths**  
  - It is unclear if components like `font_ready` or `glyph_ready` are strictly required for `text_ready` or if they can be skipped (e.g., `text_ready` might work with `runtime_ready` alone).  
  - The necessity of `layout_ready` for `preview_ready` is confirmed, but whether it is required for `screen_ready` remains untested.  

- **Resource Constraints**  
  - The number of work units and calls is not explicitly tracked in the trajectory, but minimizing steps is critical to avoid exhausting resources.  

---

**Preserved Exceptions:**

- **Font Installation**  
  - `font_ready` can be installed directly after `runtime_ready` and `glyph_ready` (confirmed in trajectory).  

- **Glyph Installation**  
  - `glyph_ready` requires `runtime_ready` (confirmed in trajectory).  

- **Text Installation**  
  - `text_ready` requires `runtime_ready`, `glyph_ready`, and `font_ready` (confirmed in trajectory).  

- **Layout Installation**  
  - `layout_ready` requires `glyph_ready`, `font_ready`, and `text_ready` (confirmed in trajectory).  

- **Submit Timing**  
  - Submit immediately after achieving the required output to avoid invalid actions (e.g., installing `raster` after `text_ready` in trajectory).  
```