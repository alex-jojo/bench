

# Markdown Skill: Sequential Component Installation and Prerequisite Management for Export Readiness

## Application Procedure
1. **Initialize**: Use `inspect` to verify `starting_stock` and confirm `available_outputs` before any installations.  
2. **Install Dependencies**: Follow the sequence `runtime → glyph → font → text → layout → pdf` to ensure all prerequisites for `export_ready` are met.  
3. **Install Export**: After completing the above sequence, install `install_export` to produce `export_ready`.  
4. **Submit**: Once `export_ready` is in `available_outputs` and no work units remain, use `submit_installation` to finalize the task.  

## Conditional Rules
- **Prerequisite Check**: Before installing any component, verify its prerequisites are in `available_outputs` using `inspect`. Missing prerequisites void the image.  
- **Order Constraints**:  
  - `runtime_ready` must be installed first to enable subsequent components.  
  - `glyph_ready` and `font_ready` must precede `text_ready`.  
  - `layout_ready` and `pdf_ready` must be installed before `export_ready`.  
- **Work Unit Limits**: Track remaining work units. Each installation consumes 1 unit; submission costs 0. Do not submit if work units are exhausted.  
- **Single-Use Rule**: Installing a component already in `available_outputs` voids the image. Avoid redundant installations.  
- **Submission Validity**: Submit only when `export_ready` is present and all prerequisites are satisfied.  

## Supported Cases
- **Standard Workflow**: The sequence `runtime → glyph → font → text → layout → pdf → export` ensures all dependencies are met for `export_ready`.  
- **Independent Reordering**: Components like `font` or `text` may be reordered if their dependencies are satisfied, but the observed trajectory prioritizes `runtime → glyph → font` for `font_ready`.  
- **Failed Installations**: Installing `export` before `pdf` or `layout` fails due to missing prerequisites (observed in the trajectory).  

## Unresolved Cases
- **Alternative Dependencies**: The exact prerequisites for `export_ready` are inferred (e.g., `pdf_ready` and `layout_ready`), but unobserved dependencies (e.g., `raster_ready` or `screen_ready`) may exist.  
- **Work Unit Variability**: The observed trajectory used 7 work units (initial 11 → final 4). Alternative sequences may require different unit counts, but this is untested.  
- **Component Flexibility**: While `print_ready` or `preview_ready` may depend on `layout_ready`, their prerequisites are not explicitly defined in the tools.  

## Evidence-Ruled Out
- **Invalid Orders**: Installing `export` without `pdf` or `layout` fails (observed in the trajectory).  
- **Premature Submission**: Submitting before `export_ready` is available triggers an invalid action (observed in step 7).  
- **Redundant Installations**: Installing `runtime` or `glyph` after their prerequisites are met voids the image (observed in the trajectory).  

## Preserved Alternatives
- **Unlisted Dependencies**: `export_ready` might depend on components like `screen_ready` or `raster_ready`, which were not tested.  
- **Resource Constraints**: A different sequence could exhaust work units earlier, but this is untested.  
- **Component Independence**: `font_ready` may not strictly require `glyph_ready` or `runtime_ready` in other contexts, but the observed trajectory confirms their necessity.  

## Notes
- This skill applies to tasks requiring `export_ready` as the final output.  
- The sequence is optimal for the observed case but may not generalize to all scenarios.  
- Always use `inspect` to verify `available_outputs` before installing components to avoid irreversible failures.