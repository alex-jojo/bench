

### Reusable Skill: Component Installation Dependency Chain

**Rule:**  
Each component installation requires prior installation of its dependencies, which form a hierarchical chain. The base dependency is **Runtime**, followed by **Glyph**, then **Font**, **Layout**, **Text**, **Raster**, **Print**, **Screen**, **PDF**, and **Preview**. Components further down the chain depend on all preceding components. For example:  
- **Export** requires: Runtime → Glyph → Font → Layout → PDF  
- **Font** requires: Runtime → Glyph  
- **Layout** requires: Runtime → Glyph → Font  
- **PDF** requires: Runtime → Glyph → Font → Layout  
- **Preview** requires: Runtime → Glyph → Font → Text → Raster → Screen  
- **Print** requires: Runtime → Glyph → Font → Text → Raster  
- **Raster** requires: Runtime → Glyph → Font → Text  
- **Screen** requires: Runtime → Glyph → Font → Text → Raster  
- **Text** requires: Runtime → Glyph → Font  

**Applicability:**  
1. **Install dependencies in order** (e.g., Runtime first, then Glyph, Font, etc.) to avoid irreversible failures.  
2. **Reuse existing components** in the starting stock (e.g., skip Runtime if already present).  
3. **Submit only when all required outputs are ready** (e.g., `export_ready` for Export installation).  

**Unresolved Cases:**  
- Some trajectories (e.g., R04, R08) suggest that non-critical components (e.g., Text, Layout) might be installed out of order if dependencies are met, but this is not explicitly confirmed.  
- The exact dependency chain for **Preview** and **Screen** may involve optional components (e.g., Raster for Screen).  

**Counterexample Check:**  
- **Failed Trajectory CU12-R02:** Attempted to install `export_ready` without completing `layout_ready` and `pdf_ready`, violating the dependency chain.  
- **Successful Trajectory CU12-R01:** Installed all prerequisites (`runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`) before `export_ready`.  

**Action:** Always inspect the `available_outputs` and ensure all dependencies are met before installing a target component.