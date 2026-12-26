

```markdown
# Sequential Component Installation with Dependency Validation

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify `available_outputs` and `remaining_resources`. Confirm `starting_stock` components are present.
2. **Install Required Components in Order**: Follow dependency chains to install components sequentially, ensuring prerequisites are met before each step.
3. **Validate Prerequisites**: Before installing a component, use `inspect` to confirm all required dependencies are in `available_outputs`.
4. **Submit When Ready**: Submit `submit_installation` only when all outputs in `available_outputs` are complete, including those not explicitly named in `required_output`.

## Conditional Rules
- **Dependency Chain for Export**: Install `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, then `export` in sequence. Skipping any step voids the image.
- **Runtime and Glyph Prerequisites**: Install `runtime` before `glyph`, and `glyph` before `font` (confirmed by trajectory success).
- **Text Readiness**: Install `font` and `glyph` before `text`. Avoid unrelated components like `raster` unless prerequisites are confirmed.
- **Print Dependency**: Install `layout` before `print` to avoid `missing_processing_prerequisite` errors.
- **Submission Condition**: Submit only when all `available_outputs` are ready. Omitting any component (e.g., `raster`) invalidates the image.
- **Single-Use Installation**: Reinstalling or skipping components voids the image. Each tool must be used exactly once.

## Supported Cases
- **Confirmed Sequences**: 
  - `runtime → glyph → font → text → layout → raster → pdf → export` for `export_ready`.
  - `runtime → glyph → font → text → layout → raster → print` for `print_ready`.
- **Independent Installations**: Components like `screen` or `preview` may be reordered if they do not affect the target output.
- **Prerequisite Failures**: Installing `pdf` without `layout` or `text` triggers `missing_processing_prerequisite` (e.g., in CU08-R02).

## Unresolved Cases
- **Exact Prerequisites**: 
  - `print_ready` may require `layout_ready` or other components not explicitly listed (e.g., `pdf_ready`).
  - `preview_ready` depends on unobserved prerequisites (e.g., `layout_ready`, `export_ready`).
- **Alternative Orders**: 
  - `pdf_ready` could depend on `layout`/`raster`/`text` in different sequences, but this is untested.
  - `screen_ready` may or may not require `text_ready` based on hidden dependencies.
- **Resource Constraints**: Work unit exhaustion during final steps (e.g., `install_export`) could cause failure, but this is not explicitly confirmed.

## Evidence Rules Out
- **Skipping Steps**: Installing `export` without `pdf` or `raster` voids the image (CU08-R01).
- **Unrelated Installations**: Installing `pdf` without `layout` or `text` triggers failure (CU08-R02).
- **Redundant Actions**: Reinstalling `font` after `font_ready` is already present voids the image.

## Actionable Guidance
- Use `inspect` after each installation to verify `available_outputs`.
- Prioritize components with explicit dependencies (e.g., `layout` for `print`, `text` for `font`).
- Submit only when all `available_outputs` are complete, including unlisted components.
```