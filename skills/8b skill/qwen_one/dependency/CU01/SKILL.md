

### Reusable Skill: Component Installation Sequence with Prerequisite Checks

**Supported Rules:**
1. **Dependency Chain Order:**  
   Install components in the sequence: `runtime → glyph → font → text → layout → pdf → [target component]`. This order ensures all prerequisites are met before installing the target component.  
   - *Applicability:* For tasks requiring `export`, `font`, `glyph`, `layout`, `pdf`, `text`, or `screen` as the final output.  
   - *Counterexample:* Tasks like `preview` or `print` may require additional steps (e.g., `screen` or `raster`), but the core dependency chain remains valid for most cases.  

2. **Skip Preexisting Components:**  
   If the starting stock includes a component (e.g., `runtime_ready`), skip its installation.  
   - *Applicability:* When the initial state already contains components in the dependency chain.  
   - *Counterexample:* If a prerequisite is missing (e.g., `runtime` not present), the chain must start from the first missing component.  

3. **Validate Prerequisites Before Installation:**  
   Inspect available outputs after each step to confirm all required components are present. If a prerequisite is missing, the installation fails.  
   - *Applicability:* For all components except those with independent dependencies (e.g., `preview` may require `screen`).  
   - *Counterexample:* Tasks like `preview` or `print` may fail if intermediate steps (e.g., `screen`, `raster`) are omitted.  

4. **Submit Only When All Required Outputs Are Ready:**  
   Submit the installation only after the target component and all prerequisites are installed.  
   - *Applicability:* For all work orders with a `required_output`.  
   - *Unresolved Cases:* If the target component has alternative dependencies (e.g., `preview` requires `screen` and `raster`), the sequence may need adjustment.  

**Unresolved Alternatives:**  
- **Component-Specific Dependencies:** Some components (e.g., `preview`, `print`) may require additional steps not covered by the core chain (e.g., `screen`, `raster`).  
- **Parallel Installation:** Independent operations (e.g., `install_raster` or `install_screen`) could be reordered, but the core dependency chain must remain intact.  

**Example Application:**  
For a task requiring `export_ready`, install:  
1. `install_runtime` (if not present).  
2. `install_glyph` (if not present).  
3. `install_font` (if not present).  
4. `install_text` (if not present).  
5. `install_layout` (if not present).  
6. `install_pdf` (if not present).  
7. `install_export`.  
8. `submit_installation`.  

This sequence ensures all prerequisites are met, avoiding failures due to missing dependencies.