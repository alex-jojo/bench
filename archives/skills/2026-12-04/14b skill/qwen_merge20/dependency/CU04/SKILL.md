

# Skill: Component Installation Sequence for Work Order Completion

**Application Procedure**  
1. **Inspect** to verify `available_outputs` and `episode_completed_operations`.  
2. **Identify required_output** (e.g., `export_ready`, `font_ready`, `layout_ready`, etc.).  
3. **Install prerequisites in sequence** based on the required output’s dependency chain (see Conditional Rules below).  
4. **Reuse completed outputs** to avoid redundant installations.  
5. **Submit** using `submit_installation` only when all required outputs are confirmed in `available_outputs`.  

---

### Conditional Rules for Component Installation  

| Required Output | Required Installation Sequence | Notes |
|------------------|----------------------------------|-------|
| `export_ready` | `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_export` | Confirmed by successful trajectory (CU04-R01, CU04-R09). Installing `export_ready` directly or out-of-order voids the image (CU04-R02, CU04-R08). |
| `font_ready` | `install_runtime` → `install_glyph` → `install_font` | `runtime_ready` is required (CU04-R03, CU04-R04). `glyph_ready` is optional but recommended (CU04-R03). |
| `glyph_ready` | `install_runtime` → `install_glyph` | `runtime_ready` is required (CU04-R05, CU04-R06). Independent installations of `font`, `text`, or `screen` do not affect `glyph_ready` (CU04-R06). |
| `layout_ready` | `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` | Confirmed by trajectory (CU04-R07). `glyph`, `font`, and `text` are prerequisites (CU04-R08). |
| `pdf_ready` | `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` | Confirmed by trajectory (CU04-R09). Installing `pdf_ready` without `layout_ready` voids the image (CU04-R10). |
| `print_ready` | `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_raster` → `install_print` | Confirmed by trajectory (CU04-R13). `raster_ready` is a prerequisite (CU04-R14). |
| `raster_ready` | `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_raster` | Confirmed by trajectory (CU04-R15). Installing `raster_ready` without `pdf_ready` or `layout_ready` voids the image (CU04-R16). |
| `screen_ready` | `install_runtime` → `install_glyph` → `install_screen` | `runtime_ready` is required (CU04-R18). `glyph_ready` is optional but present in starting_stock (CU04-R17). |
| `text_ready` | `install_runtime` → `install_glyph` → `install_font` → `install_text` | Confirmed by trajectory (CU04-R19). `runtime_ready` is required (CU04-R20). |
| `preview_ready` | `install_runtime` → `install_glyph` → `install_screen` → `install_preview` | Confirmed by trajectory (CU04-R11). However, another trajectory failed due to a missing prerequisite (CU04-R12). |

---

### Unresolved Cases  

1. **Preview Dependency Ambiguity**  
   - **Conflict**: One trajectory confirms `preview_ready` can be installed after `runtime`, `glyph`, and `screen` (CU04-R11). Another fails due to an untested prerequisite (CU04-R12).  
   - **Action**: Use `inspect` to verify if `layout_ready` or `raster_ready` are required before installing `preview_ready`.  

2. **Alternative Installation Orders**  
   - **Uncertainty**: Some components (e.g., `font_ready`, `layout_ready`) may allow reordering of prerequisites (CU04-R03, CU04-R07).  
   - **Action**: Test minimal sequences (e.g., skip `glyph_ready` for `font_ready`) if no conflicts arise.  

3. **Print and Raster Prerequisites**  
   - **Uncertainty**: `print_ready` and `raster_ready` may require untested components like `export_ready` or `export_ready` (CU04-R14, CU04-R16).  
   - **Action**: Install `export_ready` or `layout_ready` before attempting `print` or `raster`.  

4. **Font and Glyph Independence**  
   - **Uncertainty**: `font_ready` may not strictly require `glyph_ready` (CU04-R04).  
   - **Action**: Install `font_ready` directly if `runtime_ready` is present and `glyph_ready` is not needed.  

---

### Key Constraints  

- **Voiding Rule**: Installing a component with unmet prerequisites or reusing an already-ready component **voids the image** (per public task rules).  
- **Work Units**: Each installation consumes 1 work unit. Submit only when all required outputs are ready.  
- **Submission**: Use `submit_installation` only when `available_outputs` matches the required output.  

---

### Example Workflow for `export_ready`  

1. `inspect` to confirm `runtime_ready` is in `starting_stock`.  
2. `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_export`.  
3. `submit_installation` when `export_ready` is confirmed.  

**Note**: Avoid installing unrelated components (e.g., `install_print`, `install_raster`) during this sequence to prevent voiding the image.