

### Reusable Skill: Component Installation Dependency Chain

**Supported Rules:**
1. **Runtime is a foundational prerequisite** for all components. Always install `runtime_ready` first unless already present.
2. **Glyph requires runtime** (`runtime_ready`). Install `glyph_ready` after runtime.
3. **Font requires runtime and glyph**. Install `font_ready` after both are installed.
4. **Layout requires font and glyph**. Install `layout_ready` after font and glyph.
5. **PDF requires font, layout, and glyph**. Install `pdf_ready` after font, layout, and glyph.
6. **Export requires font, layout, pdf, and glyph**. Install `export_ready` after all four.
7. **Text requires runtime, glyph, and font**. Install `text_ready` after these.
8. **Raster requires runtime, glyph, font, and text**. Install `raster_ready` after these.
9. **Screen requires runtime, glyph, font, text, and raster**. Install `screen_ready` after these.
10. **Print requires runtime, glyph, font, text, raster, and layout**. Install `print_ready` after these.
11. **Preview requires runtime, glyph, font, text, raster, layout, and screen**. Install `preview_ready` after these.

**Applicability:**
- **Success Cases**: Trajectories like `CU12-R01`, `CU12-R03`, `CU12-R05`, `CU12-R07`, `CU12-R09`, `CU12-R11`, `CU12-R13`, `CU12-R15`, `CU12-R17`, `CU12-R19` followed the dependency chain correctly.
- **Failure Cases**: Trajectories like `CU12-R02`, `CU12-R04`, `CU12-R06`, `CU12-R08`, `CU12-R10`, `CU12-R12`, `CU12-R14`, `CU12-R16`, `CU12-R18`, `CU12-R20` failed due to missing prerequisites (e.g., installing `export_ready` before `font_ready`, `layout_ready`, or `pdf_ready`).

**Unresolved Cases:**
- **Ambiguity in Dependencies**: Some components (e.g., `preview_ready`, `print_ready`) require additional prerequisites not explicitly listed in the trajectories. For example, `preview_ready` in `CU12-R08` failed after installing `raster_ready`, suggesting `preview_ready` may require `layout_ready` or `screen_ready` as well.
- **Optional Components**: Trajectories like `CU12-R03` (font installation) skipped `layout_ready` and `pdf_ready`, implying some components may have optional dependencies depending on the target.

**Action Strategy:**
- **Check Available Outputs**: Use `inspect` to verify existing components.
- **Install Prerequisites Sequentially**: Follow the dependency chain (runtime → glyph → font → layout → text → raster → screen → preview → print → pdf → export).
- **Skip Already Installed Components**: Avoid redundant installations to save work units.
- **Submit Only When All Required Outputs Are Ready**: Ensure the target component’s prerequisites are fully met before calling `submit_installation`.

This skill ensures minimal calls by prioritizing prerequisites and reusing existing components, avoiding irreversible failures due to missing dependencies.