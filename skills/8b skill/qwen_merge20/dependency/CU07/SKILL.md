

# CU07 Skill: Component Installation for Export and Required Outputs  
**Application Procedure:**  
1. **Inspect Initial State:** Use `inspect` to confirm `available_outputs` and `starting_stock` (e.g., `runtime_ready`).  
2. **Install Dependencies in Order:** Follow the validated sequence `glyph → font → text → layout → raster → pdf → export` to ensure all prerequisites for `export_ready` are met.  
3. **Verify Prerequisites Before Critical Steps:**  
   - `install_export` requires `layout_ready`, `pdf_ready`, and `raster_ready` (confirmed by failures in R02 and R10).  
   - `install_preview` and `install_print` require `layout_ready` or other unlisted dependencies (R12, R14).  
4. **Submit Only When All Required Outputs Are Ready:** Confirm `export_ready` is in `available_outputs` before calling `submit_installation`.  

---

### **Conditional Rules**  
1. **Dependency Chain for Export:**  
   - Install `glyph_ready` first (no prerequisites).  
   - Install `font_ready` after `glyph_ready` (R03, R04).  
   - Install `text_ready` after `font_ready` (R04, R19).  
   - Install `layout_ready` after `text_ready` (R08, R11).  
   - Install `raster_ready` after `layout_ready` (R16).  
   - Install `pdf_ready` after `raster_ready` (R09, R10).  
   - Install `export_ready` last (R01, R02).  

2. **Prerequisite Validation:**  
   - `install_export` fails if any of `layout_ready`, `pdf_ready`, or `raster_ready` are missing (R02).  
   - `install_preview` requires `layout_ready` or other unlisted dependencies (R12).  
   - `install_print` requires `preview_ready` or unlisted components (R14).  

3. **Work Unit Management:**  
   - Each installation consumes 1 work unit. Monitor `remaining_calls` to avoid premature exhaustion (R06).  

4. **Submission Condition:**  
   - Submit only when `export_ready` is in `available_outputs` (R01, R09).  

---

### **Preserved Alternatives**  
- **Independent Installations:** Components like `install_screen` or `install_font` can be reordered if they do not conflict with critical dependencies (R17, R04).  
- **Optional Components:** `preview_ready` or `print_ready` may be installed independently but are not required for `export_ready` (R11, R14).  

---

### **Unresolved Cases**  
1. **Alternative Paths for Export:**  
   - Could `pdf_ready` or `raster_ready` be skipped? The observed trajectory confirms they are required (R02, R10).  
   - Could `layout_ready` be omitted? No evidence supports this (R08).  

2. **Hidden Dependencies:**  
   - `preview_ready` may depend on `export_ready` or `raster_ready` (R12, R16).  
   - `print_ready` may require `preview_ready` or other unlisted components (R14).  

3. **Generalization Limitations:**  
   - This sequence applies only to workflows requiring `export_ready`. Other outputs like `print_ready` or `preview_ready` may require different dependencies (R11, R14).  

---

### **Evidence-Ruled Out**  
- Installing `export_ready` without `layout_ready`, `pdf_ready`, or `raster_ready` voids the image (R02).  
- Installing `font_ready` without `glyph_ready` or `runtime_ready` fails (R03, R04).  
- Submitting before `export_ready` is available results in rejection (R01).  

---

### **Conclusion**  
This skill applies to the specific task of achieving `export_ready` by installing components in the validated sequence. It prioritizes dependency validation and work unit management while acknowledging unresolved cases for other outputs. Always inspect `available_outputs` before critical steps to avoid irreversible failures.