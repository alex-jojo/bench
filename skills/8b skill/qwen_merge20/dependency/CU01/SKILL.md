

```markdown
# Skill: Component Installation and Dependency Management for Work Order Completion

## Application Procedure
1. **Inspect Initial State**: Begin by using `inspect` to determine `available_outputs` and `remaining_resources`. Confirm `starting_stock` components are present.
2. **Install Required Components**: Proceed to install components in dependency-ordered sequences, ensuring all prerequisites are met before installation.
3. **Validate Prerequisites**: Before installing any component, use `inspect` to verify that all required prerequisites are in `available_outputs`.
4. **Avoid Redundant Installations**: Only install components explicitly required by the `required_output`. Skip non-essential components to prevent voiding the image.
5. **Submit When Ready**: Submit the installation once all requested outputs are in `available_outputs` and no prerequisites are missing.

## Conditional Rules
### 1. **Export Ready**
- **Install Order**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`, then `export_ready`.
- **Prerequisites**: `export_ready` requires at least one of `layout_ready`, `text_ready`, or `runtime_ready` (confirmed by failure in R02). Ensure these are installed before `install_export`.

### 2. **Font Ready**
- **Install Order**: `runtime_ready` → `glyph_ready` → `font_ready` (validated in R03 and R04).
- **Prerequisites**: `font_ready` depends on `runtime_ready` and `glyph_ready`. Installing `font_ready` without these voids the image.

### 3. **Glyph Ready**
- **Install Order**: `runtime_ready` → `glyph_ready` (validated in R05 and R03).
- **Prerequisites**: `glyph_ready` requires `runtime_ready` (confirmed by success in R05).

### 4. **Text Ready**
- **Install Order**: `glyph_ready` → `font_ready` → `text_ready` (validated in R19 and R20).
- **Prerequisites**: `text_ready` depends on `glyph_ready` and `font_ready`. Installing `text_ready` without these voids the image.

### 5. **Layout Ready**
- **Install Order**: Directly install `layout_ready` (validated in R07). Independent installations (e.g., `runtime`, `glyph`, `font`, `text`) can precede it if dependencies are met.
- **Prerequisites**: No explicit dependencies required for `layout_ready` in this instance, but success depends on prior installations (observed in R08).

### 6. **PDF Ready**
- **Install Order**: `text_ready`, `layout_ready`, then `pdf_ready` (validated in R09 and R10).
- **Prerequisites**: `pdf_ready` requires `text_ready` or `layout_ready`. Installing `pdf_ready` without these voids the image.

### 7. **Preview Ready**
- **Install Order**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `screen_ready`, then `preview_ready` (validated in R11 and R12).
- **Prerequisites**: `preview_ready` requires `screen_ready` or `layout_ready` (confirmed by failure in R12). Ensure these are installed before `install_preview`.

### 8. **Print Ready**
- **Install Order**: `runtime_ready`, `glyph_ready`, `raster_ready`, then `print_ready` (validated in R13 and R14).
- **Prerequisites**: `print_ready` depends on `runtime_ready`, `glyph_ready`, and `raster_ready`. Installing `print_ready` without these voids the image.

### 9. **Raster Ready**
- **Install Order**: Directly install `raster_ready` (validated in R15). Independent installations (e.g., `runtime`, `glyph`, `font`, `text`) can precede it if dependencies are met.
- **Prerequisites**: No explicit dependencies required for `raster_ready` in this instance, but success depends on prior installations (observed in R16).

### 10. **Screen Ready**
- **Install Order**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, then `screen_ready` (validated in R17 and R18).
- **Prerequisites**: `screen_ready` requires `text_ready` or `layout_ready` (confirmed by failure in R18). Ensure these are installed before `install_screen`.

## Unresolved Cases
- **Export/PDF/Preview Dependencies**: Exact prerequisites for `export_ready`, `pdf_ready`, and `preview_ready` are not fully specified. The observed failures (e.g., R02, R10, R12) suggest dependencies like `layout_ready`, `text_ready`, or `screen_ready`, but these remain unconfirmed.
- **Component Order Flexibility**: Some components (e.g., `font`, `glyph`, `text`) may allow reordered installations if dependencies are met, but this is not universally validated.
- **Redundant Installations**: Installing non-essential components (e.g., `pdf_ready`, `preview_ready`) risks voiding the image, but the trajectory does not test all possible sequences.

## Notes
- **Single-Use Constraint**: Installing a component that is already ready or missing prerequisites voids the image. Always verify `available_outputs` before installation.
- **Submission Validity**: Submit only when all requested outputs are in `available_outputs`. Failed submissions (e.g., R02, R10) indicate missing prerequisites, not the target component itself.
- **Generalization Caution**: This skill is based on observed trajectories and may not apply universally. Adapt rules based on `starting_stock` and `required_output` for new cases.
```