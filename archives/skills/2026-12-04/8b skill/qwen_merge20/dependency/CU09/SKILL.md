

```markdown
# Skill: CU09 - Component Installation and Submission for Export/Text/Screen Readiness

## Application Procedure
1. **Initial Inspection**: Use `inspect` to verify `available_outputs` and `starting_stock`. Confirm `runtime_ready` is present (from starting stock) and no other components are pre-installed.
2. **Sequential Installation**: Install components in the order `runtime_ready → glyph_ready → font_ready → text_ready → layout_ready → pdf_ready → screen_ready` to fulfill dependencies for `export_ready` and `screen_ready`.
3. **Prerequisite Checks**: Before installing any component, ensure all prerequisite components listed in the sequence are already in `available_outputs`. Skip non-target components unless explicitly required.
4. **Submission**: After installing `export_ready` or `screen_ready` (depending on task), submit using `submit_installation` only when all required outputs are present in `available_outputs`.

## Conditional Rules
- **Runtime Dependency**: `glyph_ready` and `font_ready` require `runtime_ready` (already in starting stock). Installing `glyph_ready` first is valid but not mandatory; however, skipping `runtime_ready` voids the image.
- **Font and Text Dependencies**: `font_ready` depends on `glyph_ready` and `runtime_ready`. `text_ready` requires `font_ready`, `glyph_ready`, and `runtime_ready`. Installing `text_ready` without these components fails.
- **Export Prerequisites**: `export_ready` requires `pdf_ready`, which depends on `layout_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`. Missing any of these causes a `missing_processing_prerequisite` error.
- **Screen Readiness**: `screen_ready` depends on `text_ready`, `font_ready`, `glyph_ready`, and `runtime_ready`. Installing `screen_ready` without these voids the image.
- **Single-Use Constraint**: Installing a component that is already in `available_outputs` or attempting to install with missing prerequisites permanently voids the image. Avoid redundant actions.
- **Submission Validity**: Submit only when all required outputs (e.g., `export_ready` or `screen_ready`) are explicitly listed in `available_outputs`. Submitting prematurely or with incomplete outputs fails.

## Unresolved Cases
- **Export Dependency Scope**: The exact prerequisites for `export_ready` are ambiguous. While the observed sequence includes `pdf_ready`, it is unclear if `layout_ready`, `text_ready`, or other components are strictly required.
- **Alternative Installation Orders**: The trajectory’s success does not confirm if non-sequential orders (e.g., installing `pdf_ready` before `layout_ready`) are valid. This remains untested.
- **Redundant Component Installation**: Installing components like `raster_ready` or `print_ready` may not affect `export_ready` or `screen_ready`, but their inclusion could void the image if not explicitly required.
- **Prerequisite Ambiguity**: The failure of `install_print` and `install_preview` suggests unlisted dependencies, but these do not invalidate the observed dependency chains for `export_ready` or `screen_ready`.

## Caveats
- **Evidence-Based Rules**: All rules are derived from the observed trajectory. A single successful path does not guarantee universal validity for all component orders or dependency chains.
- **Work Unit Constraints**: Each installation consumes a work unit. Ensure sufficient units before critical steps (e.g., `install_export`).
- **Submission Irreversibility**: Submitting ends the order. Verify all required outputs are present before finalizing.

## Supported Cases
- **Valid Sequence**: `runtime → glyph → font → text → layout → pdf → screen` ensures all dependencies are met for `export_ready` and `screen_ready`.
- **Failed Prerequisites**: Attempting to install `export_ready` or `screen_ready` without prior components results in a voided image and order termination.
- **Independent Installations**: Legal installations may be reordered if components are independent (e.g., `install_preview` before `install_screen`), but dependencies must still be resolved.
```