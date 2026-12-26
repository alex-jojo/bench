

```markdown
# CU12 Skill: Component Installation with Dependency Verification

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify `starting_stock` and `available_outputs`. Confirm which components are pre-installed (e.g., `runtime_ready`).
2. **Install Required Components**: Install components in an order that satisfies dependencies. Prioritize critical prerequisites before installing dependent components (e.g., install `glyph_ready` and `font_ready` before `text_ready`).
3. **Verify Prerequisites**: Before installing a component (e.g., `install_export`, `install_preview`), ensure all observed prerequisites are met. Use `inspect` to check `available_outputs` for missing dependencies.
4. **Avoid Redundant Installations**: Install only components needed for the task. Unrelated components (e.g., `print_ready`) may be installed but are not required for task success.
5. **Submit When Ready**: Call `submit_installation` only when all required outputs (e.g., `font_ready`, `text_ready`, or `export_ready`) are explicitly in `available_outputs`.

## Conditional Rules
- **Rule 1: Prerequisite Order for Font**  
  Install `glyph_ready` and `runtime_ready` before `font_ready`. Failure to do so voids the image (observed in R04).  
- **Rule 2: Text Dependency Chain**  
  Install `glyph_ready` and `font_ready` before `text_ready`. This sequence was validated in R20.  
- **Rule 3: Export Prerequisites**  
  Install `layout_ready` and `text_ready` before `export_ready`. A missing prerequisite voids `install_export` (R02).  
- **Rule 4: Preview Dependencies**  
  Install `layout_ready` and `raster_ready` before `preview_ready`. A missing prerequisite voids `install_preview` (R12).  
- **Rule 5: Print Dependency**  
  Install `text_ready` before `print_ready`. A missing prerequisite voids `install_print` (R14).  
- **Rule 6: Raster Chain**  
  Install `runtime`, `glyph`, `font`, and `text` before `raster_ready`. This sequence was validated in R15.  
- **Rule 7: Single-Use Constraint**  
  Installing a component already in `available_outputs` voids the image. Avoid redundant installations (R06).  
- **Rule 8: Work Unit Management**  
  Each installation consumes one work unit. Track remaining units to avoid premature submission (R06).  

## Unresolved Cases
- **Dependency Ambiguity**:  
  - `install_export` may require `layout_ready` or `text_ready`, but this is unconfirmed (R02).  
  - `install_preview` could depend on `screen_ready` or `pdf_ready`, but this is untested (R12).  
  - `install_print` may require `layout_ready` or `raster_ready`, but the exact dependency is unresolved (R14).  
- **Alternative Paths**:  
  - `font_ready` may be installed without `glyph_ready` or `runtime_ready`, but this was not tested (R03).  
  - `layout_ready` might depend on `pdf_ready` or `preview_ready`, but this is unconfirmed (R07).  
- **Order Flexibility**:  
  - Components like `font_ready` or `text_ready` may be installed in any order if dependencies are met (R03, R19).  
  - `install_preview` could be installed before `raster_ready` if dependencies are satisfied, but this was not tested (R11).  

## Notes
- **Failure Interpretation**: A failed installation (e.g., `missing_processing_prerequisite`) rules out the possibility that the installed components were sufficient for the target output.  
- **Generalization Caution**: This skill applies to the observed trajectory and does not generalize to all workflows. Dependencies may vary based on unobserved rules.  
- **Submission Validity**: `submit_installation` is only valid when all required outputs (e.g., `font_ready`) are explicitly in `available_outputs` (R03).  
```