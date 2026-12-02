

# CU09: Component Dependency Installation Skill

## Application Procedure

1. **Inspect** available outputs and remaining resources to identify required outputs and current state.
2. **Install components in dependency order** as defined by this skill (see Conditional Rules below), reusing already completed outputs.
3. **Submit** only when all required outputs are confirmed in `available_outputs` (e.g., `export_ready`, `layout_ready`, etc.).
4. **Avoid installing extraneous components** that are not prerequisites for the required output to prevent voiding the image.

---

## Conditional Rules

### Core Dependency Chains (Observed in CU09 Trajectory)

| Target Output     | Required Prerequisites (Must Be Installed First) |
|-------------------|--------------------------------------------------|
| `export_ready`    | `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready` |
| `font_ready`      | `runtime_ready`, `glyph_ready`                  |
| `glyph_ready`     | `runtime_ready`                                 |
| `layout_ready`    | `runtime_ready`, `glyph_ready`, `font_ready`    |
| `pdf_ready`       | `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready` |
| `preview_ready`   | `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `screen_ready` |
| `print_ready`     | `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, `raster_ready` |
| `raster_ready`    | `print_ready`                                   |
| `screen_ready`    | `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready` |
| `text_ready`      | `runtime_ready`, `glyph_ready`, `font_ready`    |

### Key Constraints
- **Single-use installations**: Installing a component that is already ready or installing with a missing prerequisite voids the image and ends the order.
- **Work unit conservation**: Each installation consumes 1 work unit. Submit immediately when the required output is ready to avoid unnecessary calls.
- **Reusability**: Reuse outputs from prior installations (e.g., `runtime_ready` is preloaded in `starting_stock` and can be reused).

---

## Unresolved Cases

### Untested Possibilities
- **Alternative dependency orders**: Could components like `font_ready` be installed before `glyph_ready`? Or could `pdf_ready` be achieved without `layout_ready`? These are untested in this instance.
- **Component independence**: Are dependencies strictly required, or could subsets suffice (e.g., installing `export_ready` without `pdf_ready`)? No evidence rules this out.
- **Unlisted prerequisites**: The exact nature of some prerequisites (e.g., `print_ready` requiring `layout_ready` or `export_ready`) is unresolved and may vary by instance.

### Evidence-Ruled-Out Cases
- **Installing Export before Runtime**: This would fail due to missing foundational prerequisites (observed in the trajectory).
- **Direct installation of Raster without Print**: The trajectory confirms this voids the image.
- **Skipping required dependencies**: For example, installing `text_ready` without `font_ready` or `glyph_ready` would void the image.

---

## Preserved Alternatives

- **Reordering non-critical components**: If dependencies are not strictly enforced, alternative sequences (e.g., `font_ready` before `glyph_ready`) might work.
- **Subset dependencies**: Some components may be installable with fewer prerequisites (e.g., `preview_ready` without `screen_ready`), though this is untested.
- **Resource constraints**: Work unit exhaustion could theoretically cause failures, but this was not observed in the trajectory.

---

## Goal Scope

Focus on installing the **required output** (e.g., `export_ready`, `layout_ready`, etc.) by following the observed dependency chain. Avoid installing components not needed for the goal to conserve work units and prevent voiding the image. Use `inspect` to confirm prerequisites before installation. Submit only when the required output is explicitly available in `available_outputs`.