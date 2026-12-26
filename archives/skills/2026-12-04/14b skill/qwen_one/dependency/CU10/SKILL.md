

### Reusable Skill: Component Installation Dependency Chain

**Rule:**  
Each component installation requires prior installation of its prerequisites, starting with `Runtime`. The required sequence for delivering a target component (e.g., `export_ready`) is determined by a dependency chain:  
`Runtime → Glyph → Font → Text → Raster → PDF → Export` (for Export). Similar chains exist for other components (e.g., `Layout` requires `Font`, `Glyph`, and `Runtime`; `Preview` requires `Layout`, `Screen`, etc.).  

**Applicability:**  
- Always install `Runtime` first if not already present in starting_stock.  
- Install prerequisites in the observed order (e.g., `Glyph`, `Font`, `Text`, `Raster`, `PDF`) before attempting to install the target component (e.g., `Export`).  
- Use `inspect` to confirm available outputs and ensure prerequisites are met before installing a component.  

**Unresolved Alternatives:**  
- Some components (e.g., `Layout`, `Screen`) may have overlapping prerequisites, but their exact dependency order is not fully clarified in the data.  
- The necessity of intermediate components (e.g., `Raster` for `PDF`) is inferred from successful cases but may vary in edge scenarios.  

**Counterexamples:**  
- Attempting to install `Export` without `PDF` (e.g., CU10-R02) or `PDF` without `Raster` (e.g., CU10-R10) results in failure.  
- Installing non-prerequisite components (e.g., `Screen` before `Layout` in CU10-R08) does not void the image but may delay submission.  

**Action Plan:**  
1. Check starting_stock for `Runtime`. If missing, install it first.  
2. Install prerequisites in the observed sequence (e.g., `Glyph`, `Font`, `Text`, `Raster`, `PDF`) for the target component.  
3. Submit once the target output (e.g., `export_ready`) is available.  
4. Avoid installing components with unmet prerequisites (e.g., `Export` without `PDF`).  

This rule minimizes calls by prioritizing prerequisite fulfillment in a single, ordered workflow.