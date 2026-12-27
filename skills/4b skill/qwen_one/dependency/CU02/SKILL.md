

```markdown
# Installation Skill: Component Dependency Chain

## Supported Rules
1. **Runtime Prerequisite**: Always install `runtime_ready` first, even if already present, to unlock subsequent components.
2. **Sequential Installation**: Install components in the order of `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, and final required output (e.g., `export_ready`, `font_ready`).
3. **Final Output**: Submit only when the required output is the last installed component in the sequence.
4. **Prerequisite Check**: Avoid installing a component if its prerequisites (e.g., `runtime`, `glyph`, `font`) are not already installed.

## Applicability
- **Order**: Install `runtime_ready` first, followed by `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`, and the target output.
- **Validation**: Ensure the required output is the final component installed before submission.
- **Error Handling**: If a component is already installed, avoid reinstalling it (voids the image). If prerequisites are missing, the installation fails.

## Unresolved Cases
- **Component Overlap**: Some components (e.g., `glyph_ready`) may be prerequisites for multiple outputs, requiring careful sequence management.
- **Starting Stock Variability**: Cases with pre-installed components (e.g., `runtime_ready`) may require skipping redundant installations.

## Example Workflow
For `export_ready`:
1. `install_runtime`
2. `install_glyph`
3. `install_font`
4. `install_text`
5. `install_layout`
6. `install_pdf`
7. `install_export`
8. `submit_installation`

For `font_ready`:
1. `install_runtime`
2. `install_glyph`
3. `install_font`
4. `submit_installation`
```