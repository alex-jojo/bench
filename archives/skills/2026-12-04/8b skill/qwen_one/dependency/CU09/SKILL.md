

### Reusable Skill: Installation Dependency Chain with Prerequisite Validation

**Supported Rules:**  
1. **Prerequisite Order:**  
   - Install `runtime` first if not already present.  
   - Follow with `glyph`, then `font`.  
   - Proceed to install additional components required for the target (e.g., `layout`, `pdf`, `text`, `screen`, etc.) in the sequence observed in successful cases.  
   - Ensure all dependencies for the target component are installed before attempting to install it.  

2. **Skip Existing Components:**  
   - If a prerequisite (e.g., `runtime`) is already available in `starting_stock`, skip reinstalling it.  
   - Use `inspect` to verify available outputs before proceeding.  

3. **Validation Before Final Installation:**  
   - Submit only after confirming all required outputs (e.g., `export_ready`, `font_ready`) are present.  
   - Avoid installing a component if a prerequisite is missing, as this triggers a `candidate_void` failure.  

**Applicability:**  
- Works for tasks requiring `export`, `font`, `layout`, `pdf`, `preview`, `print`, `raster`, `screen`, or `text` as the final output.  
- Assumes dependencies follow the sequence: `runtime → glyph → font → [additional dependencies] → target`.  

**Unresolved Cases:**  
- **Ambiguity in Dependencies:** Some components (e.g., `preview`, `print`) require additional steps (e.g., `text`, `screen`, `raster`) not explicitly tied to the core chain.  
- **Alternative Paths:** Cases like `CU09-R02` (export) failed due to missing `layout`/`pdf`, but the core chain (runtime, glyph, font) was incomplete.  

**Example Workflow:**  
1. `install_runtime` (if not present).  
2. `install_glyph`.  
3. `install_font`.  
4. Install required intermediates (e.g., `layout`, `pdf` for `export`).  
5. Install target component.  
6. `submit_installation` only if all outputs are confirmed.  

This skill prioritizes sequential dependency validation and avoids redundant steps, ensuring minimal calls and avoiding irreversible failures.