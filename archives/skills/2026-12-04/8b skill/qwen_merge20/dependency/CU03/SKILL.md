

# Sequential Component Installation for Export and Target Output Readiness  
**Application Procedure:**  
1. **Inspect** the starting stock and available outputs to confirm prerequisites.  
2. **Install components in the required order** based on dependencies (see Conditional Rules).  
3. **Submit** only after the required output (e.g., `export_ready`, `layout_ready`, etc.) is confirmed in `available_outputs`.  
4. **Avoid redundant or conflicting installations** (e.g., installing a component already present or with missing prerequisites).  
5. **Monitor work units** to ensure installations do not exceed available resources.  

---

### **Conditional Rules**  
1. **Runtime Dependency**  
   - `install_runtime` is always required as a foundational prerequisite.  
   - **Precedence**: Must be installed first for all dependent components (e.g., `font`, `glyph`, `text`).  

2. **Font Installation**  
   - **Requires**: `runtime_ready` and `glyph_ready` (per R03).  
   - **Alternative**: May only require `runtime_ready` (per R04).  
   - **Action**: Install `font_ready` only if both or one prerequisite is confirmed via `inspect`.  

3. **Glyph Installation**  
   - **Requires**: `runtime_ready` (per R06).  
   - **Optional Dependency**: May require `font_ready` or `text_ready` in other contexts (unresolved).  

4. **Text Installation**  
   - **Requires**: `font_ready` and `glyph_ready` (per R19).  
   - **Action**: Install `text_ready` only after both prerequisites are confirmed.  

5. **Layout Installation**  
   - **Requires**: `text_ready`, `font_ready`, and `glyph_ready` (per R07).  
   - **Action**: Install `layout_ready` only after all three are confirmed.  

6. **PDF Installation**  
   - **Requires**: `layout_ready` (per R10).  
   - **Action**: Install `pdf_ready` only after `layout_ready` is confirmed.  

7. **Export Installation**  
   - **Requires**: `pdf_ready`, `layout_ready`, and `text_ready` (per R01).  
   - **Action**: Install `export_ready` only after all prerequisites are confirmed.  

8. **Preview Installation**  
   - **Requires**: `layout_ready` or `text_ready` (per R12).  
   - **Action**: Install `preview_ready` only if at least one prerequisite is confirmed.  

9. **Print Installation**  
   - **Requires**: `glyph_ready`, `font_ready`, and `raster_ready` (per R14).  
   - **Action**: Install `print_ready` only after all three are confirmed.  

10. **Raster Installation**  
    - **Requires**: `runtime_ready`, `glyph_ready`, and `font_ready` (per R15).  
    - **Action**: Install `raster_ready` only after all three are confirmed.  

11. **Screen Installation**  
    - **Requires**: `layout_ready` or `text_ready` (per R18).  
    - **Action**: Install `screen_ready` only if at least one prerequisite is confirmed.  

---

### **Unresolved Cases**  
1. **Font Dependency Conflict**:  
   - `font_ready` may require `runtime_ready` and `glyph_ready` (R03) or only `runtime_ready` (R04).  
   - **Resolution**: Confirm via `inspect` before installation.  

2. **Preview Prerequisites**:  
   - The exact missing prerequisite for `preview_ready` (e.g., `layout_ready`, `export_ready`) is unspecified (R12).  

3. **PDF Dependencies**:  
   - `pdf_ready` may require additional components (e.g., `layout_ready`, `text_ready`) beyond `layout_ready` (R10).  

4. **Export Prerequisites**:  
   - The sequence `runtime → glyph → font → text → layout → pdf → export` (R01) may not be strictly required (R02).  

5. **Order Flexibility**:  
   - Independent installations (e.g., `font`, `glyph`, `text`) may be reordered if dependencies are met (R07).  

6. **Resource Constraints**:  
   - Work unit limits may affect installation order or success, but this is not explicitly tested (R07).  

---

### **Submission Conditions**  
- Submit only when the **target output** (e.g., `export_ready`, `layout_ready`) is confirmed in `available_outputs`.  
- **Invalid Submission**: Submitting before all required outputs are installed voids the image (per R02).  

---

### **Key Constraints**  
- **Single-Use Rule**: Installing a component already present or with missing prerequisites voids the image.  
- **Reusability**: Reuse completed outputs (e.g., `runtime_ready`) for subsequent installations.  
- **Inspection**: Use `inspect` to verify `available_outputs` and `remaining_calls` before each action.  

--- 

**Note**: This skill applies to the observed instance (CU03) and is not generalized to all scenarios. Unresolved cases may require additional testing or context-specific adjustments.