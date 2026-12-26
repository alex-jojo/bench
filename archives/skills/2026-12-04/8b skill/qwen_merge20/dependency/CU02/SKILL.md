

# Markdown Skill: Sequential Component Installation with Dependency Verification  

## Application Procedure  
1. **Inspect Initial State**: Use `inspect` to confirm starting_stock and available_outputs.  
2. **Install Required Components**: Follow the dependency sequence to install components incrementally, ensuring prerequisites are met.  
3. **Avoid Redundant Steps**: Skip non-essential components (e.g., `preview`, `print`) unless their dependencies are explicitly validated.  
4. **Submit When Ready**: Call `submit_installation` only after all required outputs are present in `available_outputs`.  

---

## Conditional Rules  
### **1. Prerequisite Validation**  
- **Install `runtime_ready` first**: All components (e.g., `glyph`, `font`, `text`, `layout`, `pdf`, `screen`, `print`, `raster`) depend on `runtime_ready`.  
- **Install `glyph_ready` after `runtime`**: `glyph` requires `runtime` (confirmed in CU02-R05).  
- **Install `font_ready` after `runtime`**: Direct installation is possible if `runtime_ready` is present (CU02-R03), but may require `glyph_ready` in other contexts (CU02-R19).  
- **Install `text_ready` after `runtime`, `glyph`, and `font`**: Explicitly required for `text_ready` (CU02-R19).  
- **Install `layout_ready` after `runtime`, `glyph`, `font`, and `text`**: Required for `layout` (CU02-R07).  
- **Install `pdf_ready` after `layout`, `text`, and `runtime`**: Prerequisites unconfirmed but inferred from failure (CU02-R10).  
- **Install `raster_ready` after `runtime` and `glyph`**: Confirmed in CU02-R15.  
- **Install `print_ready` after `runtime`, `glyph`, and `raster`**: Confirmed in CU02-R13.  
- **Install `screen_ready` after `layout`, `text`, and `runtime`**: Confirmed in CU02-R17.  
- **Install `export_ready` after `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf`**: Observed in CU02-R01 but unconfirmed as direct prerequisites (CU02-R02).  

### **2. Single-Use Constraint**  
- Installing a component that is already ready or missing prerequisites voids the image (CU02-R02, CU02-R08).  
- Reinstalling a component or skipping steps (e.g., installing `pdf` before `layout`) triggers irreversible failure (CU02-R10).  

### **3. Submission Condition**  
- Submit only when all required outputs (e.g., `font_ready`, `layout_ready`, `export_ready`) are present in `available_outputs`.  
- Submission fails if any required output is missing (CU02-R08).  

### **4. Resource Management**  
- Each installation consumes 1 work unit. Prioritize required outputs to avoid premature resource exhaustion (CU02-R08).  

---

## Unresolved Cases  
1. **Exact Prerequisites for `export_ready`, `pdf_ready`, and `screen_ready`**:  
   - The failure in CU02-R02 and CU02-R10 indicates missing dependencies, but the exact components (e.g., `layout_ready`, `text_ready`) are unconfirmed.  
   - `screen_ready` may require additional components (e.g., `layout` or `raster`) not explicitly stated.  

2. **Alternative Installation Orders**:  
   - While the observed sequence works (e.g., `runtime → glyph → font → text → layout → pdf → export`), other orders (e.g., `pdf` before `layout`) may also succeed, as dependencies are not fully defined (CU02-R07, CU02-R09).  

3. **Hidden Dependencies**:  
   - `preview_ready` may depend on `layout_ready` or `export_ready` (CU02-R12), but this is untested.  
   - `print_ready` may require `raster_ready` as a prerequisite (CU02-R14).  

4. **Irreversible Failures**:  
   - Installing non-essential components (e.g., `preview`, `print`) after the required output is achieved risks voiding the image (CU02-R08).  

---

## Preserved Alternatives  
- **Font Installation**: May succeed independently if `runtime_ready` is present (CU02-R03), but could require `glyph_ready` in other contexts (CU02-R19).  
- **Glyph Installation**: Always requires `runtime_ready` (CU02-R05), but may depend on `font` or `text` in other workflows.  
- **Preview Installation**: Requires `layout_ready` or `export_ready` (CU02-R12), but this is unconfirmed.  

---

## Evidence-Based Exceptions  
- **Font Installation**: Succeeded without `glyph_ready` or `text_ready` in CU02-R03 but may fail otherwise (CU02-R19).  
- **Export Installation**: Failed in CU02-R02 due to missing prerequisites, but succeeded in CU02-R01 with a sequential sequence.  
- **Print Installation**: Failed in CU02-R14 due to missing `raster_ready` or `layout_ready`, but succeeded in CU02-R13 with a valid sequence.  

---

## Final Notes  
- **Prioritize Required Output**: Focus on the target output (e.g., `font_ready`, `layout_ready`) and avoid installing unrelated components unless their dependencies are explicitly validated.  
- **Verify Dependencies**: Use `inspect` to confirm available_outputs before installing components that may depend on unlisted prerequisites.  
- **Submit Only When Complete**: Ensure all required outputs are present in `available_outputs` before calling `submit_installation`.  

This skill synthesizes all observed rules, resolves conflicts by conditions, and highlights unresolved dependencies for further validation.