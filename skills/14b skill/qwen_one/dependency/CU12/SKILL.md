

### Skill: Component Installation Dependency Resolution

**Rules for Installation Order and Prerequisites:**

1. **Runtime is a universal prerequisite** for all components. If not already present in `starting_stock`, it must be installed first.
2. **Glyph** must be installed after Runtime (and before Font, Layout, etc.).
3. **Font** requires Runtime and Glyph.
4. **Layout** requires Runtime, Glyph, and Font.
5. **Export, PDF, Print, Preview, Screen** require Runtime, Glyph, Font, and Layout. 
   - **Export** and **PDF** additionally depend on Layout.
   - **Print** requires Raster (after Text).
   - **Preview** and **Screen** require Raster and Text (after Font and Layout).
6. **Text** is required for components like Preview, Screen, and Print, and must be installed after Font.
7. **Raster** is required for Preview, Screen, and Print, and must follow Text.

**Applicability:**
- Always install components in the order: `Runtime → Glyph → Font → Layout → [Text/Raster] → [Target Component]`.
- Use `inspect` to confirm existing components (e.g., if `runtime_ready` is already present, skip its installation).
- Avoid installing unnecessary components (e.g., `preview_ready` without prior `text_ready` or `raster_ready` will fail).

**Unresolved Cases:**
- The exact dependency chain for **Screen** and **Preview** (e.g., whether `text_ready` or `raster_ready` can be reordered) is not fully tested in the data.
- Whether installing components like `layout_ready` or `font_ready` after the required output (e.g., `export_ready`) would void the image (not tested in examples).

**Action Plan:**
- For a given `required_output`, identify its dependency chain from the rules above.
- Install only the missing components in the correct order, reusing existing outputs from `starting_stock`.
- Submit once all required outputs are ready.