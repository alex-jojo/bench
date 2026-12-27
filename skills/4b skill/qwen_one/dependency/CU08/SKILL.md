

**Skill: Install Required Component After All Non-Ready Components**  
**Applicability:**  
- Install all components not already present in `starting_stock` (excluding the required output) first.  
- Install the **required output** last to ensure prerequisites are met.  
- Reuse existing outputs (e.g., `runtime_ready`) and avoid installing redundant components.  

**Rules:**  
1. **Check Starting Stock:** Identify components already available in `starting_stock`.  
2. **Install Missing Components:** Install all components not in `starting_stock` (in any order, as dependencies are implicit).  
3. **Finalize with Required Output:** Install the required output (e.g., `export_ready`, `font_ready`) only after all other components are installed.  

**Unresolved Cases:**  
- **Dependencies:** No explicit dependencies are defined in the problem. Success depends on installing all non-ready components before the target.  
- **Work Units:** Ensure sufficient work units are available to avoid installation failures.  

**Example:**  
For `CU08-R01` (required: `export_ready`):  
- Install `glyph`, `font`, `text`, `layout`, `raster`, `pdf` (non-ready components).  
- Install `export_ready` last.  

**Counterexample:**  
In `CU08-R02`, attempting to install `export_ready` directly failed because `glyph`, `font`, etc., were not installed first.  

**Action:**  
Always install all non-ready components before the required output to avoid `missing_processing_prerequisite` errors.