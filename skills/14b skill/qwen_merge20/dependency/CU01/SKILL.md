

```markdown
# Component Installation Skill for Export-Ready Workflows

## Application Procedure

1. **Inspect Initial State**  
   Use `inspect` to confirm `starting_stock` and available outputs. Identify required outputs (e.g., `export_ready`) and missing components.

2. **Install Prerequisites in Order**  
   Follow the dependency chain:  
   `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `export_ready`  
   Reuse existing outputs (e.g., `runtime_ready` from `starting_stock`) to avoid redundant calls.

3. **Verify Prerequisites Before Installation**  
   For any component, ensure all prerequisites are in `available_outputs` (e.g., `layout_ready` is required for `export_ready`, `preview_ready`, and `screen_ready`). Use `inspect` to confirm.

4. **Install Target Component**  
   Execute the final install (e.g., `install_export`) only after all prerequisites are satisfied.

5. **Submit When Ready**  
   Call `submit_installation` when all required outputs (e.g., `export_ready`) are in `available_outputs`. Avoid installing unrelated components after submission.

---

## Conditional Rules

### Required Prerequisites
- **`export_ready`** requires: `layout_ready`, `pdf_ready`, `text_ready`, `font_ready`, `glyph_ready`, `runtime_ready`  
- **`layout_ready`** requires: `text_ready`, `font_ready`, `glyph_ready`, `runtime_ready`  
- **`pdf_ready`** requires: `layout_ready`, `text_ready`, `font_ready`, `glyph_ready`, `runtime_ready`  
- **`preview_ready`** requires: `layout_ready`, `text_ready`, `font_ready`, `glyph_ready`, `runtime_ready`  
- **`screen_ready`** requires: `text_ready`, `font_ready`, `glyph_ready`, `runtime_ready`  
- **`font_ready`** requires: `glyph_ready`, `runtime_ready`  
- **`text_ready`** requires: `font_ready`, `glyph_ready`, `runtime_ready`  
- **`glyph_ready`** requires: `runtime_ready`  
- **`raster_ready`** requires: `glyph_ready`, `font_ready`, `text_ready`, `runtime_ready`  
- **`print_ready`** requires: `runtime_ready`, `glyph_ready`, `raster_ready`  

### Resource Constraints
- Each installation consumes 1 work unit. Submit immediately after achieving required outputs to avoid wasting units.
- Failed installations (e.g., `install_export` without `layout_ready`) void the image and end the order.

### Reusability
- Reuse outputs from `starting_stock` (e.g., `runtime_ready`) to avoid redundant calls.
- Avoid installing components already present in `available_outputs`.

---

## Unresolved Cases

1. **Alternative Dependency Chains**  
   - Could `pdf_ready` be achieved without `layout_ready`? Unconfirmed.  
   - Could `preview_ready` bypass `layout_ready` with other components? Untested.

2. **Optional Components**  
   - Are `raster_ready` or `screen_ready` strictly required for `export_ready`? Not explicitly stated.  
   - Could `font_ready` be skipped if `text_ready` is the only goal? Unverified.

3. **Prerequisite Ambiguity**  
   - The exact dependencies for `print_ready` and `preview_ready` are not fully documented.  
   - Some failures (e.g., `install_pdf`) may stem from unlisted prerequisites like `export_ready` or `screen_ready`.

4. **Reordering Possibilities**  
   - Are components like `font_ready` and `text_ready` interchangeable in dependency chains? Unconfirmed.  
   - Could `layout_ready` be installed before `pdf_ready`? Not tested in this instance.

---

## Preserved Exceptions

- **Failed Installations**: Attempting to install a component with unmet prerequisites (e.g., `export_ready` without `layout_ready`) permanently voids the image.  
- **Resource Limits**: No work units left prevent further installations.  
- **Submission Timing**: Submit only after all required outputs are confirmed to avoid unnecessary calls.
```