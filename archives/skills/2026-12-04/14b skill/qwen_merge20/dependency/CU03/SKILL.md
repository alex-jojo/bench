

# Skill: Component Installation and Dependency Management for CU03

**Application Procedure**  
1. **Inspect** the current state using `inspect` to confirm `available_outputs` and `starting_stock`.  
2. **Identify the required_output** (e.g., `export_ready`, `font_ready`, etc.).  
3. **Determine the prerequisite chain** based on observed dependencies (see Conditional Rules).  
4. **Install components in sequence**, reusing existing outputs from `starting_stock` or prior installations.  
5. **Submit** via `submit_installation` only when all required outputs are confirmed in `available_outputs`.  

---

## **Conditional Rules**  

### **Prerequisite Chains (Observed Dependencies)**  
| Required Output | Required Prerequisites (Installation Order) | Notes |
|----------------|---------------------------------------------|-------|
| `export_ready` | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` | All must be installed in sequence; skipping any voids the image. |
| `font_ready` | `runtime_ready` → `glyph_ready` | `runtime_ready` is in `starting_stock`; `glyph_ready` must be installed first. |
| `glyph_ready` | `runtime_ready` | Directly installable if `runtime_ready` is present (e.g., from `starting_stock`). |
| `layout_ready` | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` | All must be installed in sequence. |
| `preview_ready` | `runtime_ready` → `glyph_ready` → `font_ready` → `raster_ready` → `screen_ready` | Fails if any component in this chain is missing. |
| `print_ready` | `runtime_ready` → `glyph_ready` → `font_ready` → `raster_ready` | `runtime_ready` is in `starting_stock`; others must be installed in sequence. |
| `raster_ready` | `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` | All must be installed in sequence. |
| `screen_ready` | `runtime_ready` → `glyph_ready` → `font_ready` → `raster_ready` | All must be installed in sequence. |
| `text_ready` | `runtime_ready` → `glyph_ready` → `font_ready` | `runtime_ready` is in `starting_stock`; others must be installed in sequence. |

---

## **Key Constraints**  
- **Single-Use Installation**: Installing a component with missing prerequisites voids the image and ends the order.  
- **Reuse Existing Outputs**: Use components from `starting_stock` (e.g., `runtime_ready`) to avoid redundant installations.  
- **Minimal Calls**: Submit immediately once `required_output` is ready; avoid installing unrelated components (e.g., `pdf_ready` if `export_ready` is the target).  
- **Work Units**: Each installation consumes 1 work unit. Submitting uses 0 work units.  

---

## **Unresolved Cases**  
1. **Alternative Dependency Chains**:  
   - Some components (e.g., `preview_ready`, `screen_ready`) may have untested alternative dependency orders (e.g., `font` before `glyph`).  
   - `export_ready` might require additional components like `layout_ready` or `raster_ready` beyond the observed chain.  

2. **Component Sufficiency**:  
   - `glyph_ready` and `font_ready` may not strictly require `runtime_ready` in all contexts (though this case confirms it).  
   - `text_ready` might depend on `layout_ready` or other components not tested here.  

3. **Unspecified Prerequisites**:  
   - `install_preview` and `install_screen` may depend on unlisted components (e.g., `export_ready`, `print_ready`).  
   - The exact dependency graph for `pdf_ready` remains unclear (e.g., does it require `layout_ready`?).  

---

## **Actionable Guidance**  
- **For Export**: Install `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf` in sequence. Submit immediately after `export_ready` is confirmed.  
- **For Font**: Install `glyph` after confirming `runtime_ready` is present.  
- **For Preview**: Install `raster` and `screen` after completing `font` and `glyph`.  
- **Avoid Redundancy**: Skip components not required for the target output (e.g., `print` if `export` is the goal).  

**Example Workflow for `export_ready`**:  
1. `inspect` → confirm `runtime_ready` is in `starting_stock`.  
2. Install `glyph` → `font` → `text` → `layout` → `pdf` in sequence.  
3. Submit once `export_ready` is confirmed.  

**Note**: If any step fails due to `missing_processing_prerequisite`, the order ends irreversibly. Reuse `runtime_ready` from `starting_stock` to minimize calls.