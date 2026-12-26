

# Skill: Component Installation Dependency Chain Synthesis for CU06

## Application Procedure
1. **Inspect** the current `available_outputs` and `starting_stock` to identify pre-existing components.
2. **Identify the required_output** (e.g., `export_ready`, `font_ready`, etc.).
3. **Determine the dependency chain** for the required_output based on observed prerequisites (see Conditional Rules below).
4. **Install components in sequence**, reusing existing outputs if available and avoiding redundant installations.
5. **Submit** via `submit_installation` only when all required outputs are confirmed in `available_outputs`.

---

## Conditional Rules

### General Constraints
- **Single-use installations**: Installing a component that is already ready or installing with a missing prerequisite voids the image and ends the order.
- **Work unit limits**: Installations consume 1 work unit (if available). Inspection and submission cost zero.
- **Submit only when ready**: Submission must occur when all requested outputs are confirmed in `available_outputs`.

### Component-Specific Dependencies
- **`export_ready`**  
  Requires: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready` (in that order).  
  *Evidence: Observed sequence in CU06-R01, R09; failure without these in CU06-R02.*

- **`font_ready`**  
  Requires: `runtime_ready`, `glyph_ready` (in that order).  
  *Evidence: CU06-R03; failure without Runtime/Glyph in CU06-R04.*

- **`glyph_ready`**  
  Requires: `runtime_ready` (pre-supplied in starting_stock).  
  *Evidence: CU06-R05; failure without Runtime in CU06-R06.*

- **`layout_ready`**  
  Requires: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready` (in that order).  
  *Evidence: CU06-R07, R08; failure without `runtime_ready` in CU06-R10.*

- **`pdf_ready`**  
  Requires: `layout_ready` (and indirectly, all dependencies of `layout_ready`).  
  *Evidence: CU06-R10; failure without `layout_ready` in CU06-R09.*

- **`preview_ready`**  
  Requires: `runtime_ready`, `glyph_ready`, `font_ready`, `screen_ready` (in that order).  
  *Evidence: CU06-R11; failure without `screen_ready` in CU06-R12.*

- **`print_ready`**  
  Requires: `layout_ready` (and indirectly, all dependencies of `layout_ready`).  
  *Evidence: CU06-R14; failure without `layout_ready` in CU06-R13.*

- **`raster_ready`**  
  Requires: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready` (in that order).  
  *Evidence: CU06-R15; failure without `layout_ready` in CU06-R16.*

- **`screen_ready`**  
  Requires: `runtime_ready`, `glyph_ready`, `font_ready` (in that order).  
  *Evidence: CU06-R17; failure without these in CU06-R18.*

- **`text_ready`**  
  Requires: `runtime_ready`, `glyph_ready`, `font_ready` (in that order).  
  *Evidence: CU06-R19; failure without these in CU06-R20.*

---

## Unresolved Cases
1. **Alternative installation orders**:  
   - Some components (e.g., `font_ready`, `glyph_ready`) may be installable in different orders if prerequisites are already present (e.g., `font` after `layout` if `runtime` and `glyph` are pre-installed).  
   - No evidence rules out skipping non-critical components (e.g., `text_ready` for `pdf_ready`).

2. **Missing dependencies**:  
   - The exact prerequisites for `preview_ready` (e.g., `layout_ready` or `raster_ready`) are unconfirmed.  
   - `raster_ready` may require additional untested components (e.g., `export_ready` or `print_ready`).

3. **Resource constraints**:  
   - Work unit limits may affect installation sequences (e.g., installing `print_ready` after `raster_ready` if work units are exhausted).  
   - No evidence confirms if partial installations (e.g., skipping `font_ready` for `text_ready`) are valid.

4. **Tool-specific exceptions**:  
   - `install_screen` may not require `runtime_ready` if it is pre-supplied (e.g., in CU06-R18).  
   - `install_export` may have task-specific dependencies not observed in this instance.

---

## Key Constraints
- **Strict order matters**: All observed successes required components to be installed in the specified sequence.  
- **Avoid speculative installations**: Installing unrelated components (e.g., `pdf_ready` for `font_ready`) risks voiding the image.  
- **Submit immediately**: Once the required output is confirmed, submit to avoid unnecessary actions.  

This skill synthesizes observed dependencies and unresolved uncertainties to guide efficient, compliant installation sequences for CU06.