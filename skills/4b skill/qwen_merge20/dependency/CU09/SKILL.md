

```markdown
# Skill: Installation and Submission for Required Outputs

## Application Procedure

1. **Inspect Available Outputs**: Use the `inspect` tool to verify current `available_outputs` and `remaining_calls`. This step is mandatory before any installation.

2. **Install Components in Sequence**:
   - **Required Output**: Follow the sequence `install_runtime → install_glyph → install_font → install_layout → install_pdf → install_export` to achieve `export_ready`. This sequence is validated by the trajectory in CU09-R01 and ensures all prerequisites are met.
   - **Other Required Outputs**:
     - **font_ready**: Install `install_runtime → install_glyph → install_font` (CU09-R03).
     - **layout_ready**: Install `install_runtime → install_glyph → install_font → install_layout` (CU09-R07).
     - **pdf_ready**: Install `install_runtime → install_glyph → install_font → install_layout → install_pdf` (CU09-R09).
     - **print_ready**: Install `install_runtime → install_glyph → install_font → install_layout → install_pdf → install_raster → install_print` (CU09-R13).
     - **raster_ready**: Install `install_runtime → install_glyph → install_font → install_layout → install_pdf → install_raster` (CU09-R15).
     - **screen_ready**: Install `install_runtime → install_glyph → install_font → install_text → install_screen` (CU09-R17).
     - **text_ready**: Install `install_runtime → install_glyph → install_font → install_text` (CU09-R19).
     - **preview_ready**: Install `install_runtime → install_glyph → install_font → install_text → install_screen → install_preview` (CU09-R11).

3. **Submit When Ready**: Use `submit_installation` only after all required outputs are confirmed in `available_outputs`. Submitting before all outputs are ready is invalid.

## Conditional Rules

- **Prerequisite Check**: 
  - Installing a component without its required prerequisites voids the image and ends the order (CU09-R04, R02, R05, R14, R16).
  - Example: `install_export` requires `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, and `pdf_ready` (CU09-R01, R02, R09, R15, R16).

- **Single-Use Installation**:
  - Installing a component already ready or with missing prerequisites permanently voids the image (CU09-R04, R05, R06, R14, R16).

- **Reordering Independent Installations**:
  - Components like `install_text` or `install_raster` can be reordered as long as their dependencies are met (CU09-R03, R07, R13, R17, R19).

- **Submission Validity**:
  - Submission is valid only when all requested outputs are ready. Failed submissions (e.g., `install_export` without prerequisites) are treated as evidence against the outcome for the observed case (CU09-R02, R04, R06, R14, R16).

## Unresolved Cases

- **Export Ready Prerequisites**: While the trajectory in CU09-R01 shows that `export_ready` requires `runtime`, `glyph`, `font`, `layout`, and `pdf`, the exact dependency on `layout_ready` or `pdf_ready` is not explicitly confirmed in all sources (CU09-R02, R09, R16).

- **Preview Ready Dependencies**: The trajectory in CU09-R11 shows `preview_ready` can be installed after `runtime`, `font`, `text`, and `screen`, but dependencies on `layout_ready` or `pdf_ready` are untested (CU09-R11, R12).

- **Print Ready Prerequisites**: The failure in CU09-R14 suggests `print_ready` may require unlisted components like `preview_ready` or `raster_ready`, but this is unconfirmed (CU09-R14, R16).

- **Raster Ready Prerequisites**: The failure in CU09-R16 indicates `raster_ready` may depend on unobserved components, though the trajectory shows `layout_ready` and `pdf_ready` are installed (CU09-R16).

- **Screen Ready Dependencies**: The trajectory in CU09-R17 confirms `screen_ready` requires `runtime`, `glyph`, `font`, and `text`, but implicit dependencies on `layout_ready` or `pdf_ready` are untested (CU09-R17).

## Notes

- **Work Units**: Each installation consumes one work unit if available. If work units are exhausted, installation has no effect (CU09-R01, R04, R06).
- **Component Reuse**: Reuse supplied and completed outputs to minimize calls (CU09-R01, R04, R06).
- **Invalid Actions**: An `invalid_action_format` receipt means no action was executed (CU09-R01, R04, R06).

This skill synthesizes the observed dependencies and sequences from the sources, prioritizing tested paths while acknowledging unresolved cases where dependencies are ambiguous.
```