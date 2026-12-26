

### Reusable Skill: Component Installation Dependency Chain

**Rule:**  
Install components in a specific dependency order, starting with **Runtime**, followed by **Glyph**, **Font**, **Text**, **Layout**, and **PDF** (if required for the target). Finalize with the target component (e.g., Export, Print, etc.) only after all prerequisites are satisfied. Submit once the required output is ready.

**Applicability:**  
- **Runtime** is a universal prerequisite for all components.  
- **Glyph**, **Font**, **Text**, and **Layout** are intermediate dependencies for advanced components like **Export**, **PDF**, **Print**, and **Raster**.  
- **PDF** and **Raster** are prerequisites for **Export** and **Print**, respectively.  

**Unresolved Cases:**  
- The exact dependency order for **Preview** and **Screen** is unclear (no failures observed for these).  
- Some components (e.g., **Print**) may require **Raster**, but this was only confirmed in one successful case (CU06-R13).  

**Action Plan:**  
1. Always install **Runtime** first.  
2. Install **Glyph**, **Font**, **Text**, and **Layout** in sequence.  
3. For **Export**, add **PDF** after **Layout**. For **Print**, add **Raster** after **Layout**.  
4. Submit only when the target output (e.g., `export_ready`, `print_ready`) is in `available_outputs`.  

**Counterexamples:**  
- Failing to install **Runtime** first (e.g., CU06-R02, CU06-R04) results in `missing_processing_prerequisite`.  
- Skipping **Glyph** or **Font** before installing **Export** or **Print** causes failure (e.g., CU06-R06, CU06-R12).  

**Observation:**  
All successful trajectories followed the sequence:  
`Runtime → Glyph → Font → Text → Layout → [PDF/Raster] → Target`.  
Failed attempts omitted intermediate steps, violating dependencies.