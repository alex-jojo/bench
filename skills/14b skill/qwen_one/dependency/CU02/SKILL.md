

### Reusable Skill: Component Installation Dependencies

**Supported Rules:**
1. **Runtime Foundation**: Every component installation requires `runtime_ready` as a prerequisite. If `runtime_ready` is not present, installation of any other component will fail.
2. **Glyph Dependency**: Components like `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, `screen_ready`, `pdf_ready`, `preview_ready`, and `print_ready` require `glyph_ready` to be installed first.
3. **Sequential Prerequisites**:
   - `font_ready` requires `runtime_ready` and `glyph_ready`.
   - `text_ready` requires `runtime_ready`, `glyph_ready`, and `font_ready`.
   - `layout_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`.
   - `screen_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`.
   - `raster_ready` requires `runtime_ready` and `glyph_ready`.
   - `pdf_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`.
   - `export_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready`.
   - `preview_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `screen_ready`.
   - `print_ready` requires `runtime_ready`, `glyph_ready`, and `raster_ready`.
4. **Submission**: Submit only when the required output (e.g., `export_ready`, `font_ready`) is explicitly present in `available_outputs`. Submitting before this will fail.

**Applicability:**
- These rules apply to all work orders where the required output depends on a chain of prerequisites. For example, installing `export_ready` requires installing all intermediate components (`font`, `text`, `layout`, `pdf`) in sequence.
- If any prerequisite is missing (e.g., installing `pdf_ready` without `layout_ready`), the installation attempt will void the image.

**Unresolved Cases:**
- **Ambiguous Dependencies**: Some components (e.g., `screen_ready`, `preview_ready`) depend on multiple prerequisites (`layout_ready` and `screen_ready` for `preview_ready`). The exact order of installation for such cases is not fully clarified in the trajectories but must be inferred from successful examples.
- **Non-Linear Dependencies**: The data does not confirm whether components like `raster_ready` or `screen_ready` have dependencies beyond their explicitly listed prerequisites (e.g., `raster_ready` only requires `runtime_ready` and `glyph_ready`).

**Observations:**
- All successful installations followed the rule of installing prerequisites in sequence (e.g., `runtime` → `glyph` → `font` → `text` → `layout` → `pdf` → `export`).
- Failed installations (e.g., `CU02-R02`, `CU02-R04`) occurred when a component was installed before its prerequisites were met (e.g., installing `export` without `layout` or `pdf`).

**Action Plan:**
1. Check if `runtime_ready` is available. If not, install it first.
2. Install `glyph_ready` if not already present.
3. Proceed to install prerequisites in the order: `font`, `text`, `layout`, `screen`, `raster`, `pdf` as needed for the target component.
4. Install the target component only after all its dependencies are satisfied.
5. Submit when the required output is confirmed in `available_outputs`.