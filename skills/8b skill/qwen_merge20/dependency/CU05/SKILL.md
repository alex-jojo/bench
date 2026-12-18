

```markdown
# Markdown Skill: CU05 - Component Installation and Submission Protocol

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify `available_outputs` and `starting_stock`. Confirm which components are pre-installed (e.g., `runtime_ready`) and which are missing.
2. **Identify Target Output**: Determine the required output (e.g., `export_ready`, `font_ready`, `layout_ready`) from the task's `required_output` field.
3. **Install Missing Components**: Install components in the correct order based on dependencies. For example:
   - For `export_ready`: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`.
   - For `pdf_ready`: `runtime`, `glyph`, `font`, `text`, `layout`, then `pdf`.
   - For `preview_ready`: `runtime`, `glyph`, `font`, `text`, `raster`, `screen`, then `preview`.
   - For `print_ready`: `runtime`, `glyph`, `font`, `text`, `raster`, then `print`.
   - For `screen_ready`: `runtime`, `glyph`, `font`, `text`, `raster`, then `screen`.
   - For `text_ready`: `glyph`, `font`, then `text`.
4. **Validate Dependencies**: Before installing a component, ensure all prerequisites are present (e.g., `layout_ready` for `preview_ready`, `runtime_ready` for `font_ready`). Use `inspect` to verify.
5. **Track Resources**: Monitor `remaining_calls` and `work_units`. Avoid installing components that would exhaust resources before completing the task.
6. **Submit When Ready**: Only submit after all required outputs are in `available_outputs` and no prerequisites are missing.

## Conditional Rules
- **Dependency Chain Enforcement**: 
  - Install components in the order specified for the target output (e.g., `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`). Skipping steps voids the image.
  - For `font_ready`, install directly if `runtime_ready` is already present (no need for `glyph`/`text`). For `glyph_ready`, install directly if `runtime_ready` is present (no need for `font`/`text`).
- **Prerequisite Validation**:
  - `preview_ready` requires `layout_ready` (confirmed by failure in R012).
  - `export_ready` requires `layout_ready` and `text_ready` (confirmed by failure in R02).
  - `pdf_ready` requires `layout_ready` and `text_ready` (confirmed by failure in R010).
  - `screen_ready` requires `raster_ready` (confirmed by failure in R018).
- **Submission Condition**:
  - Submit only when the target output (e.g., `export_ready`) is in `available_outputs` and all dependencies are satisfied. Submitting prematurely voids the image.
- **Resource Constraints**:
  - Each installation consumes 1 work unit. If `work_units` reach 0 before completing the task, the installation fails. Prioritize critical components to avoid this.

## Unresolved Cases
1. **Alternative Installation Orders**:
   - For `export_ready`, the sequence `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export` is validated, but other orders (e.g., skipping `layout`) may work if dependencies are satisfied. This remains untested.
   - For `font_ready`, the skill allows direct installation if `runtime_ready` is present, but dependencies (e.g., `glyph_ready`) may exist in other contexts.
2. **Missing Prerequisites**:
   - `preview_ready` requires `layout_ready` (confirmed), but the exact prerequisites for `pdf_ready` or `screen_ready` are untested (e.g., `text_ready` or `raster_ready`).
3. **Component Independence**:
   - `glyph_ready` and `font_ready` can be installed independently of other components in some cases (e.g., R03, R04), but dependencies may exist in other workflows.
4. **Resource Management**:
   - The trajectory in R05 used 11 → 8 work units, but the exact impact of installation order on resource consumption is not generalized.

## Caveats
- A single successful trajectory does not confirm the validity of all possible sequences. Dependencies may vary based on hidden rules or context.
- Submit only when all required outputs are explicitly in `available_outputs`. Installing redundant components (e.g., `export_ready` when not needed) voids the image.
- For components like `preview_ready` or `pdf_ready`, ensure all prerequisites are installed before attempting installation to avoid irreversible failures.
```