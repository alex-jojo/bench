

# Component Installation Strategy for CU06

## Application Procedure
1. **Inspect** the current state using `inspect` to determine `available_outputs`, `starting_stock`, and remaining resources.
2. **Identify required_output** from the task goal (e.g., `export_ready`, `text_ready`).
3. **Install prerequisites in sequence** based on observed dependencies (see Conditional Rules).
4. **Submit** using `submit_installation` immediately when all required outputs are confirmed in `available_outputs`.

---

## Conditional Rules

### Core Dependency Chains
- **Export Ready** (`export_ready`):  
  Install in this strict sequence:  
  `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_export`  
  *Failure to install any intermediate step (e.g., skipping `layout` or `pdf`) voids the image.*

- **Text Ready** (`text_ready`):  
  Install: `install_runtime` → `install_glyph` → `install_font` → `install_text`  
  *Skipping `glyph` or `font` voids the image.*

- **Font Ready** (`font_ready`):  
  Install: `install_runtime` → `install_glyph` → `install_font`  
  *Skipping `runtime` or `glyph` voids the image.*

- **Layout Ready** (`layout_ready`):  
  Install: `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout`  
  *Missing any prior step voids the image.*

- **PDF Ready** (`pdf_ready`):  
  Install: `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf`  
  *Failure after installing `font` and `text` implies missing `layout` or other untested dependencies.*

- **Preview Ready** (`preview_ready`):  
  Install: `install_runtime` → `install_glyph` → `install_font` → `install_screen` → `install_preview`  
  *Unconfirmed dependencies (e.g., `layout`, `export`) may be required.*

- **Print Ready** (`print_ready`):  
  Install: `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_raster` → `install_print`  
  *Failure at any step implies missing prerequisites (e.g., `raster` or `layout`).*

- **Raster Ready** (`raster_ready`):  
  Install: `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_raster`  
  *Unconfirmed whether `runtime` alone is sufficient.*

- **Screen Ready** (`screen_ready`):  
  Install: `install_runtime` → `install_glyph` → `install_font` → `install_screen`  
  *Unconfirmed if `runtime` alone is a sufficient prerequisite.*

- **Glyph Ready** (`glyph_ready`):  
  Install: `install_glyph` directly if `runtime_ready` is in `starting_stock`.  
  *Unconfirmed if `runtime` is strictly required.*

---

## Unresolved Cases

### Dependency Ambiguities
- **Export/Print/PDF/Preview** components may require unlisted dependencies (e.g., `layout`, `export`, `raster`, or `screen`) not explicitly stated in tool descriptions.
- **Runtime** may be a universal prerequisite for all components, but this is inferred, not explicitly defined.
- **Glyph/Font/Text** dependencies may vary: e.g., skipping `glyph` for `font` or `text` might succeed in other scenarios.

### Order Flexibility
- Independent installations (e.g., `install_screen` before `install_text`) may be permissible unless voided by failure.
- No evidence confirms whether skipping intermediate steps (e.g., `layout` for `export`) is invalid or just inefficient.

### Resource Constraints
- Failed `install_pdf` or `install_print` may stem from unmet dependencies or insufficient work units, but this cannot be distinguished from the given data.

---

## Key Constraints
- **Voiding Rule**: Installing a component already present or with missing prerequisites voids the image and ends the order.
- **Minimization Rule**: Install only components necessary for the required output to minimize calls.
- **Submission Rule**: Submit immediately when all required outputs are confirmed in `available_outputs`.

---

## Example Workflow
**Goal**: `export_ready`  
1. `inspect` to confirm `starting_stock` includes `runtime_ready`.  
2. Install:  
   - `install_glyph`  
   - `install_font`  
   - `install_text`  
   - `install_layout`  
   - `install_pdf`  
   - `install_export`  
3. `submit_installation` once `export_ready` is in `available_outputs`.  

**Failure Case**:  
- If `install_pdf` fails after `font_ready`, install `layout_ready` first before retrying `install_pdf`.  

---

## Notes
- **Unconfirmed Prerequisites**: Always test components like `layout`, `raster`, or `screen` before attempting `export`, `print`, or `preview`.  
- **Redundant Steps**: Avoid installing components like `runtime` if already present in `starting_stock`.  
- **Irreversible Actions**: Failed installations (e.g., `install_print`) end the order, so verify prerequisites before proceeding.