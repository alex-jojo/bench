

# CU10 Skill: Component Installation with Dependency Management

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to confirm `starting_stock` and available resources (work units: 11).  
2. **Install Components in Required Order**: Follow dependency chains for critical outputs (e.g., `export_ready`, `print_ready`, `pdf_ready`).  
3. **Verify Prerequisites Before Installation**: Confirm all prerequisites are in `available_outputs` using `inspect`.  
4. **Submit Only When All Required Outputs Are Ready**: Use `submit_installation` after completing all requested outputs.  

---

## Conditional Rules

### **1. Export Installation**  
- **Prerequisites**: `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `pdf_ready` must be installed in that **specific order**.  
- **Failure Condition**: Missing any prerequisite voids the image.  
- **Resource Cost**: 6 work units (starting at 11, ending at 4).  

### **2. Font Installation**  
- **Prerequisites**: `runtime_ready` (from `starting_stock`) and `glyph_ready` must be installed **before** `font_ready`.  
- **Independent Installation**: `install_font` can succeed directly if `runtime_ready` is present.  
- **Failure Condition**: Installing `font_ready` without `runtime_ready` or `glyph_ready` voids the image.  

### **3. Glyph Installation**  
- **Prerequisites**: `runtime_ready` (from `starting_stock`) is sufficient.  
- **Independent Installation**: `install_glyph` succeeds directly if `runtime_ready` is present.  
- **No Additional Dependencies**: No evidence of hidden prerequisites.  

### **4. PDF Installation**  
- **Prerequisites**: `raster_ready` is explicitly required (confirmed by failure in R16).  
- **Optional Dependencies**: `layout_ready` or `text_ready` may be required in other contexts.  
- **Resource Cost**: 1 work unit per installation.  

### **5. Print Installation**  
- **Prerequisites**: `runtime`, `glyph`, `font`, `text`, and `raster` must be installed **before** `print_ready`.  
- **Failure Condition**: Missing any prerequisite voids the image.  

### **6. Preview Installation**  
- **Prerequisites**: `layout_ready` is required (confirmed by failure in R12).  
- **Alternative Dependencies**: `export_ready`, `raster_ready`, or `screen_ready` may also be required.  

### **7. Raster Installation**  
- **Prerequisites**: `runtime`, `glyph`, `font`, and `text` must be installed **before** `raster_ready`.  
- **Independent Reordering**: Non-dependent components (e.g., `font`, `glyph`) can be installed in any order.  

### **8. Screen Installation**  
- **Prerequisites**: No explicit dependencies (confirmed by success in R17).  
- **Independent Installation**: `install_screen` produces `screen_ready` directly if `runtime_ready` is present.  

### **9. Text Installation**  
- **Prerequisites**: `runtime`, `glyph`, and `font` must be installed **before** `text_ready`.  
- **Order Flexibility**: `runtime`, `glyph`, and `font` can be installed in any sequence.  

### **10. Layout Installation**  
- **Prerequisites**: `runtime_ready` is sufficient.  
- **Independent Installation**: `install_layout` succeeds directly if `runtime_ready` is present.  

---

## Unresolved Cases

1. **Export Dependency Chain**:  
   - The observed sequence (`runtime`, `glyph`, `font`, `text`, `raster`, `pdf`, `export`) is valid, but other orders (e.g., `pdf` before `raster`) may also work if dependencies are met.  

2. **PDF Alternative Dependencies**:  
   - While `raster_ready` is confirmed as a prerequisite, `layout_ready` or `text_ready` may also be required in other workflows.  

3. **Preview Dependency Chain**:  
   - `layout_ready` is confirmed as a prerequisite, but `export_ready`, `raster_ready`, or `screen_ready` may also be required.  

4. **Print Dependency Chain**:  
   - The observed sequence (`runtime`, `glyph`, `font`, `text`, `raster`, `print`) is valid, but other orders (e.g., `print` before `text`) may also work if dependencies are met.  

5. **General Dependency Flexibility**:  
   - The system allows independent installations (e.g., `install_font` without `glyph_ready`) if prerequisites are met, but some components (e.g., `export`) have strict dependency chains.  

---

## Caveats

- **Single-Use Constraint**: Installing a component that is already available or missing prerequisites voids the image.  
- **Resource Limits**: Each installation consumes 1 work unit; optimize order to avoid exceeding 11 units.  
- **Submission Validity**: Submit only when all requested outputs are in `available_outputs`.  

---

## Uncertain Cases

1. **Export Prerequisites**:  
   - The observed chain includes `pdf_ready`, but other components (e.g., `layout_ready`, `text_ready`) may also be required.  

2. **Preview Prerequisites**:  
   - The failure in R12 confirms `layout_ready` is required, but other dependencies (e.g., `export_ready`, `raster_ready`) remain untested.  

3. **Print Prerequisites**:  
   - The failure in R14 suggests `preview_ready` or `raster_ready` may be required, but this is unconfirmed.  

4. **Font Prerequisites**:  
   - While `runtime_ready` and `glyph_ready` are confirmed, `layout_ready` or `text_ready` may also be required in other contexts.  

---

## Final Notes

This skill synthesizes observed dependency chains and rules from the instance. Conflicts between rules are resolved by specifying conditions under which they apply. Unresolved cases are explicitly noted to avoid incorrect generalizations. Always use `inspect` before installing to confirm prerequisites and manage resources effectively.