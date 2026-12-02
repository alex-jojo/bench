

```markdown
# Skill: CU05 Work Order Execution

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm available outputs and remaining resources. Track `episode_completed_operations` to infer prior steps.
2. **Install Components in Order**: Follow the sequence `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and finally `install_export` to achieve `export_ready`. This sequence ensures all prerequisites are met.
3. **Check Prerequisites**: Before installing each component, verify that all required outputs from prior steps are ready. If a prerequisite is missing, the installation voids the image and ends the order.
4. **Submit When Ready**: Use `submit_installation` only when all requested outputs (e.g., `export_ready`) are explicitly ready. Submitting early is allowed if all required outputs are fulfilled, even if other components are not installed.

## Conditional Rules
- **Install Only Required Components**: Install components only if they are missing and necessary for the required output (e.g., `export_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready`).
- **Single-Use Installation**: Installing a component that is already ready or with unmet prerequisites voids the image and ends the order. For example:
  - `install_export` fails if `layout_ready` or `pdf_ready` are not installed.
  - `install_screen` fails if `layout_ready` or `pdf_ready` are missing (even if `glyph_ready`, `font_ready`, and `runtime_ready` are present).
- **Prerequisite Chains**: 
  - `install_text` requires `install_font` and `install_glyph` to be installed first.
  - `install_layout` requires `install_runtime`, `install_glyph`, `install_font`, and `install_text`.
  - `install_pdf` requires `install_runtime`, `install_glyph`, `install_font`, `install_text`, and `install_layout`.
  - `install_export` requires all prior components (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`).
- **Submit Only When All Outputs Are Ready**: Use `submit_installation` only when all requested outputs (e.g., `export_ready`) are explicitly ready. Submitting earlier is allowed if all required outputs are fulfilled, even if other components are not installed.

## Resolved Cases
- **Successful Installation Sequence**: Installing components in the order `runtime → glyph → font → text → layout → pdf → export` reliably achieves `export_ready` without voiding the image.
- **Failed Installation**: If `install_export` is attempted without `layout_ready` or `pdf_ready`, the image is voided, and the order ends.
- **Component Dependencies**: 
  - `install_text` depends on `install_font` and `install_glyph`.
  - `install_layout` depends on `install_runtime`, `install_glyph`, `install_font`, and `install_text`.
  - `install_pdf` depends on `install_runtime`, `install_glyph`, `install_font`, `install_text`, and `install_layout`.

## Unresolved Cases
- **Exact Prerequisites for `export_ready`**: The trajectory does not confirm whether `layout_ready` or `pdf_ready` are strictly required for `export_ready`. The failure of `install_export` in some cases may stem from untested dependencies.
- **Alternative Sequences**: The trajectory does not test alternative installation orders (e.g., installing `install_text` before `install_layout` or skipping `install_runtime`). The rules do not explicitly require the listed sequence.
- **System-Level Dependencies**: The failure of `install_screen` or `install_preview` may stem from unlisted dependencies (e.g., `layout_ready` or `pdf_ready`) not explicitly tied to the tool’s description.

## Notes
- **Work Units**: Installation attempts consume work units. If no work units remain, installation has no effect. Submitting and inspecting do not cost work units.
- **Submission Validity**: Submit only when all requested outputs are ready. Submitting earlier is allowed if all required outputs are fulfilled, even if other components are not installed.
- **Single-Use Rule**: Installing a component that is already ready or with missing prerequisites voids the image and ends the order, regardless of the component’s role in the task.
```