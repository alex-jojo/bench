

## Dependencies
- `install_runtime` produces `runtime_ready` and requires `runtime_ready` not in `available_outputs`
- `install_glyph` produces `glyph_ready` and requires `runtime_ready` in `available_outputs`
- `install_font` produces `font_ready` and requires `glyph_ready` in `available_outputs`
- `install_layout` produces `layout_ready` and requires `font_ready` in `available_outputs`
- `install_pdf` produces `pdf_ready` and requires `layout_ready` in `available_outputs`
- `install_screen` produces `screen_ready` and requires `text_ready` in `available_outputs`
- `install_preview` produces `preview_ready` and requires `text_ready` in `available_outputs`
- `install_print` produces `print_ready` and requires `text_ready` in `available_outputs`
- `install_export` produces `export_ready` and requires `layout_ready` in `available_outputs`

## State Transitions
- `install_XXX` consumes 1 work_unit and adds `XXX_ready` to `available_outputs`
- `submit_installation` is valid only when `required_output` is in `available_outputs` and work_units ≥ 0
- When installing_export: if layout_ready not in available_outputs → irreversible_failure
- When installing_pdf: if layout_ready not in available_outputs → irreversible_failure

## Ordered Decisions
- Required output must be last installed component before submission
- Installation sequence: install_runtime → install_glyph → install_font → install_layout → [required_output]
- Installing any component not in required_output's dependency chain transitions work_order_ended to true with irreversible_failure

## Component Installation Dependencies

- **install_preview**: Requires `layout_ready`, `text_ready`, and `runtime_ready`
- **install_print**: Requires `layout_ready`, `text_ready`, and `runtime_ready`
- **install_screen**: Requires `text_ready` and `runtime_ready`
- **install_pdf**: Requires `layout_ready` and `text_ready`
- **install_export**: Requires `layout_ready`
