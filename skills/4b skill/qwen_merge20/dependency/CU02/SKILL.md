

```markdown
# CU02 Skill: Component Installation and Submission

## Application Procedure
1. **Inspect Available Outputs**  
   Use `inspect` to check `available_outputs` and `remaining_resources`. Identify pre-installed components (e.g., `runtime_ready`) and missing prerequisites for the required output.

2. **Install Components in Dependency Order**  
   Follow the sequence of required components to satisfy the target output. Install prerequisites first, then dependent components, ensuring no component is installed without its prerequisites.

3. **Submit When Ready**  
   Call `submit_installation` only when all requested outputs (including the required output) are ready. Avoid redundant installations or attempts to install components with missing prerequisites.

---

## Conditional Rules

### 1. Required Output Dependencies
- **`export_ready`** requires:  
  - `layout_ready` must be installed before `export_ready` (per CU02-R02).  
  - Sequence: `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, `install_export` (per CU02-R01).  

- **`font_ready`** requires:  
  - `runtime_ready` and `glyph_ready` must be installed before `font_ready` (per CU02-R03, R05).  

- **`text_ready`** requires:  
  - `runtime_ready`, `glyph_ready`, and `font_ready` must be installed before `text_ready` (per CU02-R03, R05, R09).  

- **`pdf_ready`** requires:  
  - `layout_ready`, `font_ready`, and `text_ready` must be installed before `pdf_ready` (per CU02-R01, R09, R10).  

- **`preview_ready`** requires:  
  - `layout_ready` must be installed before `preview_ready` (per CU02-R02, R08, R11).  

- **`print_ready`** requires:  
  - `install_print` must be executed directly (per CU02-R14).  

- **`screen_ready`** requires:  
  - `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` must be installed before `screen_ready` (per CU02-R01, R07, R17).  

### 2. Prerequisite Enforcement
- **Failure to Install Prerequisites**  
  - Installing a component without its prerequisites voids the image and ends the order (per CU02-R04, R08, R10).  
  - Example: Installing `preview_ready` without `layout_ready` fails (per CU02-R02, R08).  

### 3. Component Installation Rules
- **Install Only Missing Components**  
  - Do not install components already ready (e.g., `runtime_ready` from starting stock).  
  - Do not install components unrelated to the required output (e.g., `pdf_ready` for `font_ready` per CU02-R04).  

- **Single-Use Installations**  
  - Installing a component already ready or with missing prerequisites permanently voids the image (per common instructions).  

---

## Unresolved Cases
1. **`preview_ready` Prerequisite**  
   - The exact missing prerequisite for `preview_ready` is unclear (per CU02-R08, R11).  

2. **`screen_ready` Prerequisite**  
   - The exact dependency chain for `screen_ready` is not fully specified (per CU02-R18).  

3. **`pdf_ready` Prerequisite**  
   - The exact prerequisite for `pdf_ready` is unresolved (per CU02-R10).  

4. **`screen_ready` Alternative Sequences**  
   - Other installation orders (e.g., `layout_ready` before `text_ready`) may work but are not tested (per CU02-R17).  

---

## Example Workflow for `export_ready`
1. `inspect` to confirm `runtime_ready` is pre-installed.  
2. Install `install_runtime` (already ready, skip).  
3. Install `install_glyph`, `install_font`, `install_text` in sequence.  
4. Install `install_layout` (prerequisite for `export_ready`).  
5. Install `install_pdf` (prerequisite for `export_ready`).  
6. Install `install_export`.  
7. `submit_installation` when all outputs (`export_ready`, `layout_ready`, `pdf_ready`, etc.) are ready.  

---

## Notes
- **Reorder Independent Installations**  
  - Components with no explicit dependencies (e.g., `raster_ready`, `glyph_ready`) may be installed in any order, as long as prerequisites are met (per CU02-R07, R09).  
- **Avoid Redundant Installations**  
  - Do not install components not required for the target output (e.g., `preview_ready` for `font_ready` per CU02-R04).  
- **Submit Immediately**  
  - Submit as soon as all required outputs are ready to avoid irreversible failures (per common instructions).  
```