

```markdown
# Skill: CU06 Installation Workflow with Dependency Resolution

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to determine `available_outputs` and `starting_stock`. Confirm pre-installed components like `runtime_ready` and identify missing prerequisites.
2. **Install Required Components Sequentially**: Follow the dependency chain to install components in the order: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `export_ready`. Install `screen_ready` after `runtime`, `glyph`, and `font`. Install `print_ready` after `layout` and `raster_ready`. Install `preview_ready` after `layout`, `text`, `font`, and `screen`.
3. **Verify Prerequisites Before Installation**: For each component, check `available_outputs` to ensure all dependencies are met. If a prerequisite is missing, install it before proceeding.
4. **Submit Only When Ready**: Submit the installation only after all required outputs (e.g., `export_ready`, `screen_ready`, or `print_ready`) are explicitly listed in `available_outputs`.

## Conditional Rules
- **Component Dependency Chain**:  
  - `export_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready` in sequence.  
  - `font_ready` requires `runtime_ready` and `glyph_ready`.  
  - `text_ready` requires `glyph_ready` and `font_ready`.  
  - `screen_ready` requires `runtime_ready`, `glyph_ready`, and `font_ready`.  
  - `print_ready` requires `layout_ready` and `raster_ready`.  
  - `preview_ready` requires `layout_ready`, `text_ready`, `font_ready`, and `screen_ready`.  
  - `raster_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`.  
- **Single-Use Constraint**:  
  - Installing a component that is already present or missing prerequisites voids the image. Avoid redundant installations.  
- **Submission Trigger**:  
  - Submit only when all requested outputs (e.g., `export_ready`, `screen_ready`, or `print_ready`) are explicitly listed in `available_outputs`.  
- **Resource Management**:  
  - Each installation consumes one work unit. Track remaining units to avoid premature exhaustion.  

## Unresolved Cases
- **Exact Dependencies**:  
  - The exact dependencies for `preview_ready`, `print_ready`, and `export_ready` are inferred from the example but not explicitly stated in the rules. Alternative sequences may work if dependencies are satisfied.  
- **Unlisted Prerequisites**:  
  - Some components (e.g., `preview_ready`) may depend on unlisted prerequisites (e.g., `layout_ready`, `export_ready`, or `raster_ready`). These require verification via `inspect`.  
- **Order Flexibility**:  
  - Independent installations (e.g., `install_font` before `install_glyph`) may be reordered, but the observed sequence aligns with the trajectory’s success.  
- **Generalization**:  
  - This skill applies to the observed case but cannot be generalized as an "always" rule. Other workflows may require different sequences or dependencies.  
- **Irreversible Failures**:  
  - Failed installations (e.g., `install_pdf` due to missing prerequisites) void the image. Reattempting without resolving dependencies will fail again.  

## Notes
- **Prioritize Prerequisites**: Always inspect `available_outputs` before installing a component. Missing prerequisites (e.g., `layout_ready` for `print_ready`) will void the image.  
- **Avoid Unnecessary Steps**: Skip installing components unrelated to the target output (e.g., `raster_ready` for `screen_ready`) unless dependencies are confirmed.  
- **Submission Validity**: Ensure all required outputs are present before submitting. Submitting prematurely will fail.  
```