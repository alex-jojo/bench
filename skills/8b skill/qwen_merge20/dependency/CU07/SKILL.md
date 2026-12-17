

```markdown
# CU07 Skill: Component Installation Workflow with Dependency Management

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm `available_outputs` includes `runtime_ready` (starting stock) and identify missing components.
2. **Install Prerequisites Sequentially**: Follow the validated dependency chain to install components in the order:  
   `glyph → font → text → layout → raster → pdf → export`  
   (for `export_ready`), or other component-specific sequences as required.
3. **Verify Prerequisites Before Installation**: Ensure all dependencies for a component are installed before attempting to install it (e.g., `font_ready` requires `glyph_ready` and `runtime_ready`).
4. **Submit When Ready**: Use `submit_installation` only after all required outputs (e.g., `export_ready`, `preview_ready`, or `print_ready`) are in `available_outputs`.

## Conditional Rules
- **Dependency Chain for Export**:  
  - `export_ready` requires `pdf_ready` and `layout_ready` (confirmed by failure in R02).  
  - `pdf_ready` depends on `layout_ready`, `text_ready`, and `raster_ready` (R09, R10).  
  - `layout_ready` requires `text_ready`, `font_ready`, and `glyph_ready` (R08, R17).  
  - `font_ready` requires `glyph_ready` and `runtime_ready` (R03, R04).  
- **Independent Installations**:  
  - Components like `preview_ready` can be installed independently if prerequisites are met (R11).  
  - `raster_ready` does not strictly depend on other components (R15).  
- **Single-Use Constraint**:  
  - Installing a component with missing prerequisites voids the image (R02, R14).  
- **Resource Management**:  
  - Each installation consumes 1 work unit. Monitor `remaining_calls` to avoid premature exhaustion (R06).  

## Supported Cases
- **Required Output for Export**:  
  - Install `glyph → font → text → layout → raster → pdf → export` to ensure `export_ready` is installed last (R01, R09).  
- **Font Installation**:  
  - Install `runtime → glyph → font` to satisfy `font_ready` (R03, R04).  
- **Preview Installation**:  
  - Install `install_preview` directly to achieve `preview_ready` (R11).  
- **Print Installation**:  
  - Install `layout → raster → print` to satisfy `print_ready` (R13, R14).  

## Unresolved Cases
- **Export Prerequisites**:  
  - The exact prerequisites for `export_ready` are unresolved (could include `layout`, `pdf`, or `raster`).  
- **Alternative Paths**:  
  - Skipping components like `font` or `raster` might achieve `export_ready` in fewer steps, but this is untested (R01).  
- **Hidden Dependencies**:  
  - `preview_ready` may depend on unlisted components (e.g., `layout_ready`) in other contexts (R12).  
- **Generalization Limits**:  
  - Sequences validated for `export_ready` do not apply to workflows requiring `print_ready` or `preview_ready` (R01, R11).  

## Evidence-Ruled Out
- **Invalid Sequences**:  
  - Installing `export_ready` without `pdf_ready` or `layout_ready` voids the image (R02).  
  - Installing `font_ready` without `glyph_ready` or `runtime_ready` fails (R04).  
- **Unnecessary Components**:  
  - `runtime_ready` is already present and does not need to be installed again (R03).  

## Preserved Alternatives
- **Reordering Independent Components**:  
  - `install_preview` can be reordered with `install_raster` if dependencies are met (R11).  
- **Parallel Installations**:  
  - `install_text` and `install_font` can be installed in parallel if prerequisites are satisfied (R04).  

## Final Notes
- Submit only when all required outputs (e.g., `export_ready`, `preview_ready`) are present in `available_outputs`.  
- Use `inspect` to verify dependencies before critical steps (e.g., `install_export`, `install_print`).  
- This skill applies to the specific instance described; generalization to other workflows is not guaranteed.  
```