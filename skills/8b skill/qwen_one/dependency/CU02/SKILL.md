

### Skill: Sequential Component Installation with Prerequisite Checks

**Supported Rules:**  
1. **Prerequisite Chain Installation:**  
   - For any target component (e.g., `export_ready`, `font_ready`), install components in the order:  
     `runtime → glyph → font → text → layout → pdf → [target]`.  
   - Each component depends on all prior components in the chain.  
   - **Example:** To install `export_ready`, ensure `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready` are installed first.  

2. **Skip Already Installed Prerequisites:**  
   - If a prerequisite (e.g., `runtime_ready`) is already present in `starting_stock`, skip reinstallation.  
   - **Example:** In `CU02-R02`, `runtime_ready` was pre-existing, so `glyph` was installed next, but `export` failed due to missing `font` and `text`.  

3. **Independent Reordering of Non-Prerequisite Steps:**  
   - Non-prerequisite components (e.g., `screen`, `print`, `raster`) can be installed after the core chain if needed, but their installation may fail without prior dependencies.  
   - **Example:** `CU02-R16` failed to install `print` because `screen` was not in the core chain.  

4. **Submission Only After All Required Outputs Are Ready:**  
   - Submit only after the target component (e.g., `export_ready`) and all prerequisites are installed.  
   - **Example:** `CU02-R01` succeeded by installing all prerequisites before submitting.  

**Unresolved Cases:**  
- **Ambiguity in Non-Core Dependencies:**  
  - Components like `preview`, `raster`, or `screen` may require additional prerequisites beyond the core chain (e.g., `screen` needs `layout` and `text` in `CU02-R17`).  
  - **Action:** Explicitly verify dependencies for non-core components using `inspect` before installation.  

- **Overlapping Prerequisite Chains:**  
  - Some components (e.g., `pdf`) may share dependencies with others (e.g., `layout`).  
  - **Action:** Prioritize the core chain for the target component, then handle additional dependencies as needed.  

**Key Takeaway:**  
Install components in the core sequence (`runtime → glyph → font → text → layout → pdf → target`) and validate prerequisites with `inspect` to avoid failures. Submit only when all required outputs are ready.