

```markdown
# Skill: Component Installation Dependency Management for CU08

## Application Procedure
1. **Inspect** the current state using `inspect` to confirm available outputs and remaining resources.
2. **Install prerequisites** in the correct sequence based on observed dependencies:
   - **Runtime** is a foundational prerequisite for most components (Export, Glyph, Font, Text, Layout, Raster, Preview).
   - **Glyph** must be installed before Font and Text.
   - **Font** and **Text** are prerequisites for Layout and Screen.
   - **Layout** is required for Preview and PDF.
   - **Raster** requires Runtime, Glyph, Font, Text, and Layout.
   - **Print** requires Runtime, Glyph, Font, Text, Layout, and Raster.
3. **Install only missing components** for the target output. Avoid redundant installations to prevent image voiding.
4. **Submit** when all required outputs are confirmed in `available_outputs`.

---

## Conditional Rules

### Prerequisite Dependencies
- **Runtime** must be installed first for most components (Export, Glyph, Font, Text, Layout, Raster, Preview).
- **Glyph** is a prerequisite for Font and Text.
- **Font** and **Text** are prerequisites for Layout and Screen.
- **Layout** is required for Preview and PDF.
- **Raster** requires Runtime, Glyph, Font, Text, and Layout.
- **Print** requires Runtime, Glyph, Font, Text, Layout, and Raster.

### Installation Constraints
- **Single-use installations**: Installing a component with missing prerequisites voids the image.
- **Reuse existing outputs**: If `runtime_ready` or other components are already present in `starting_stock`, skip redundant installations.
- **Submit only when all required outputs are ready**: Submission ends the order and costs zero work units.

---

## Unresolved Cases

### Uncertain Dependencies
- **Print**: Exact prerequisites are unconfirmed (may require `layout_ready` or `raster_ready` beyond observed dependencies).
- **Raster**: Whether `layout_ready` or other components are strictly required (trajectory shows success with prior components, but independence untested).
- **Screen**: Potential dependencies on `layout_ready` or `export_ready` remain untested.
- **Export**: While `runtime_ready` is confirmed as a prerequisite, dependencies on `layout_ready` or other components are untested in this instance.

### Conflicting Evidence
- **Font**: Some trajectories suggest it can be installed directly with `runtime_ready`, while others imply `glyph_ready` is required. This may depend on `starting_stock` or unlisted dependencies.
- **Layout**: Whether it requires all prior components (Runtime, Glyph, Font, Text) or only a subset remains unresolved.

---

## Notes
- **Inspect** before installing to validate prerequisites and avoid irreversible failures.
- **Avoid installing unrelated components** (e.g., `export` when `layout` is untested) unless dependencies are explicitly confirmed.
- **Submit immediately** when the target output is ready to minimize calls.
```