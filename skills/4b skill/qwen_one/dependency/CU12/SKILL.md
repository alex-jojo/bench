

**Skill: Install Required Component After All Prerequisites Are Met**  
**Applicable Rules:**  
1. **Dependency Chain:** Install components in order of prerequisites. For example:  
   - `export_ready` requires `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, and `pdf_ready`.  
   - `pdf_ready` requires `layout_ready` and `font_ready`.  
   - `layout_ready` requires `font_ready` and `glyph_ready`.  
   - `font_ready` requires `glyph_ready` and `runtime_ready`.  
   - `glyph_ready` requires `runtime_ready`.  

2. **Prerequisite Check:** Before installing a component, ensure all its dependencies are already installed. If a prerequisite is missing, install it first.  

3. **Reuse Existing Outputs:** If a component is already available (e.g., `runtime_ready` in starting stock), skip reinstallation.  

4. **Order of Installation:** Follow the dependency chain to minimize calls. For example:  
   - Start with `install_runtime`, then `install_glyph`, `install_font`, `install_layout`, `install_pdf`, and finally `install_export`.  

**Unresolved Cases:**  
- **Conflicting Dependencies:** If a component has multiple paths (e.g., `print_ready` requires `raster_ready` or `text_ready`), prioritize based on the trajectory’s success.  
- **Missing Prerequisites in Starting Stock:** If a prerequisite is absent (e.g., `glyph_ready` in CU12-R02), install it first before proceeding.  

**Example Workflow:**  
- For `export_ready`:  
  1. Install `runtime_ready` (if not present).  
  2. Install `glyph_ready`.  
  3. Install `font_ready`.  
  4. Install `layout_ready`.  
  5. Install `pdf_ready`.  
  6. Install `export_ready`.  

**Validation:**  
- **Success:** If all prerequisites are met, install the target component and submit.  
- **Failure:** If a prerequisite is missing, the installation fails (e.g., CU12-R02’s `export_ready` failed due to missing `layout_ready`/`pdf_ready`).  

**Outcome:**  
This skill ensures minimal calls by leveraging dependency chains and reusing existing outputs, avoiding invalid installations.