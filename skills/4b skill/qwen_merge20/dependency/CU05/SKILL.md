

```markdown
# CU05 Skill: Component Installation and Submission

## Application Procedure
1. **Inspect Available Outputs**: Use `inspect` to verify current `available_outputs` and remaining resources.
2. **Install Components in Order**: Follow the sequence `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, and finally `export` to achieve `export_ready`. This sequence ensures all prerequisites are met.
3. **Check Prerequisites**: Before installing any component, confirm that all required prerequisites are already in `available_outputs`. Missing prerequisites void the image.
4. **Submit When Ready**: Use `submit_installation` only when all requested outputs (e.g., `export_ready`) are confirmed in `available_outputs`.

## Conditional Rules
- **Export Dependency**: `export_ready` requires all prior components (`runtime`, `glyph`, `font`, `text`, `layout`, `pdf`) to be installed. Installing `export` without these voids the image.
- **Component Prerequisites**: 
  - `glyph_ready` requires `runtime_ready`.
  - `font_ready` requires `runtime_ready` and `glyph_ready`.
  - `text_ready` requires `runtime_ready`, `glyph_ready`, and `font_ready`.
  - `layout_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`.
  - `pdf_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`.
  - `preview_ready` and `screen_ready` depend on unobserved prerequisites (e.g., `layout_ready`, `export_ready`, or `pdf_ready`), which are not explicitly stated in the rules.
- **Single-Use Installation**: Installing a component already ready or with missing prerequisites voids the image and ends the order.
- **Submit Only When Ready**: Submit only when all requested outputs are confirmed in `available_outputs`.

## Unresolved Cases
- **Preview and Screen Dependencies**: The failure of `install_preview` and `install_screen` in some instances suggests hidden dependencies (e.g., `layout_ready`, `export_ready`, or `pdf_ready`), but these are not explicitly confirmed in the tools or trajectory.
- **Alternative Sequences**: While the sequence `runtime → glyph → font → text → layout → pdf → export` is validated, alternative orders for prerequisite components (e.g., `layout` before `pdf`) may also work if dependencies are met.
- **System-Level Constraints**: Some dependencies (e.g., `preview_ready`) may depend on system-level factors (e.g., work units, tool-specific constraints) not explicitly tied to installed components.

## Supported Actions
- Install `install_font` to achieve `font_ready` when it is the required output.
- Install `install_runtime` first to ensure dependencies for `glyph_ready`, `font_ready`, and subsequent components.
- Submit only when all requested outputs are confirmed in `available_outputs`.

## Notes
- Failed submissions (e.g., `candidate_void`) are evidence against the specific case but do not invalidate general rules.
- The skill preserves the observed dependency hierarchy but acknowledges that alternative valid sequences for prerequisite components may exist.
- Install only missing components needed for the required output; avoid installing redundant or unneeded components.
```