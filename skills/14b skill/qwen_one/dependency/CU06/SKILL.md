

### Reusable Skill: Component Installation Dependency Chain

**Supported Rules:**
1. **Runtime is a foundational prerequisite** for all components except itself. It must be installed first if not already present in the starting stock.
2. **Glyph** must be installed before **Font**, **Text**, **Layout**, **PDF**, **Raster**, **Print**, **Screen**, or **Preview**.
3. **Font** is required before **Text**, **Layout**, **PDF**, **Raster**, **Print**, **Screen**, or **Preview**.
4. **Text** is a prerequisite for **Layout**, **PDF**, **Raster**, and **Print**.
5. **Layout** is required for **PDF** and **Export**.
6. **PDF** is a prerequisite for **Export**.
7. **Raster** is required for **Print**.
8. **Screen** is required for **Preview**.

**Applicability:**
- These dependencies are inferred from successful trajectories where components were installed in a specific order. Failed attempts (e.g., installing `export` without `pdf` or `layout`) confirm that missing prerequisites void the image.
- Independent operations (e.g., installing `screen` for `preview` without `text` or `layout`) are valid if they do not violate the dependency chain.

**Unresolved Cases:**
- **Overlapping Dependencies**: Some components (e.g., `text`, `layout`) are prerequisites for multiple components. The order of installation for non-conflicting components (e.g., `raster` and `screen`) is flexible.
- **Optional Components**: No evidence suggests optional installations; all components appear to be required for their dependent outputs.

**Action Plan:**
1. **Check Starting Stock**: Use `inspect` to confirm existing outputs and identify missing prerequisites.
2. **Install Prerequisites in Order**: Follow the dependency chain (Runtime → Glyph → Font → Text → Layout → PDF → Export, etc.) to ensure all required components are installed.
3. **Submit Only When Ready**: Use `submit_installation` once the target output (e.g., `export_ready`) is confirmed in `available_outputs`.

**Example:**
- To deliver `export_ready`, install `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf` in sequence before `export`. Skipping any step (e.g., `pdf`) will cause `export` installation to fail.