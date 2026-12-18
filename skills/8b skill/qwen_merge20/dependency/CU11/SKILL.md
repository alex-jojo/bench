

```markdown
# Skill: Component Installation with Dependency Validation and Resource Management  

## Application Procedure  
1. **Inspect Initial State**: Use `inspect` to confirm `starting_stock` and available outputs.  
2. **Install Required Components**: Follow the sequence `runtime → glyph → font → layout → text → pdf → preview → print → raster → screen` to satisfy dependencies.  
3. **Validate Prerequisites**: Before installing a component, ensure all required prerequisites are in `available_outputs` (e.g., `font_ready` requires `glyph_ready` and `runtime_ready`).  
4. **Track Work Units**: Each installation consumes 1 work unit; ensure remaining units (initial 11 → final 5) are sufficient for all steps.  
5. **Submit Only When Ready**: Submit `submit_installation` only after all required outputs (e.g., `export_ready`, `text_ready`, or `preview_ready`) are installed.  

## Conditional Rules  
- **Dependency Chain**:  
  - `glyph_ready` requires `runtime_ready`.  
  - `font_ready` requires `glyph_ready` and `runtime_ready`.  
  - `layout_ready` requires `font_ready` and `runtime_ready`.  
  - `text_ready` requires `font_ready`, `glyph_ready`, and `runtime_ready`.  
  - `pdf_ready` requires `layout_ready`, `font_ready`, and `runtime_ready`.  
  - `preview_ready` requires `layout_ready`, `text_ready`, and `pdf_ready`.  
  - `print_ready` requires `layout_ready`, `text_ready`, and `raster_ready`.  
  - `raster_ready` requires `layout_ready`, `text_ready`, and `font_ready`.  
  - `screen_ready` requires `layout_ready`, `text_ready`, and `pdf_ready`.  
  - `export_ready` requires `layout_ready`, `text_ready`, and `pdf_ready`.  

- **Submission Condition**:  
  - Submit only after the required output (e.g., `export_ready`, `text_ready`, or `preview_ready`) is in `available_outputs`.  
  - Confirm via `inspect` that no prerequisites are missing.  

- **Resource Management**:  
  - Use `inspect` to monitor remaining work units and calls (initial 13 → final 6).  
  - Avoid installing unnecessary components to preserve work units.  

- **Error Handling**:  
  - If `install_*` fails with `missing_processing_prerequisite`, reinspect `available_outputs` and install missing components.  
  - If work units deplete prematurely, prioritize critical components (e.g., `runtime`, `layout`, `text`).  

## Unresolved Cases  
1. **Unknown Dependencies**:  
   - `export_ready` may require additional components (e.g., `preview_ready` or `print_ready`) not explicitly listed.  
   - `preview_ready` may depend on `screen_ready` or `raster_ready`, which are untested.  

2. **Alternative Installation Orders**:  
   - Reordering independent components (e.g., `install_print` before `install_font`) may work if dependencies are met.  
   - `pdf_ready` might not strictly require `layout_ready` or `text_ready` in all contexts.  

3. **Generalization Limitations**:  
   - This skill applies to the observed trajectory but does not confirm universal rules for all component interdependencies.  
   - Starting_stock with pre-installed components (e.g., `runtime_ready`) may alter required steps.  

4. **Irreversible Failures**:  
   - No failed steps were recorded in the observed case, so scenarios with missing prerequisites or resource exhaustion remain untested.  

## Notes  
- This skill prioritizes the observed sequence but preserves flexibility for untested dependencies and alternative workflows.  
- Always use `inspect` to validate `available_outputs` before installing components.  
- Submit only when all required outputs are confirmed to avoid voiding the image.  
```