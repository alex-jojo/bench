

### Reusable Skill: Component Installation Dependency Chain

**Rule:**  
Install components in a specific dependency order, starting with `Runtime`, followed by `Glyph`, then prerequisite components for the target output, and finally the target component. Submit only when all required outputs are ready.

**Applicability:**  
- **Runtime** is a universal prerequisite for all components.  
- **Glyph** is a foundational dependency for most components (e.g., `Font`, `Text`, `Raster`, `PDF`, `Export`, `Preview`, `Print`).  
- **Font** and **Text** are prerequisites for `Raster`, `PDF`, and `Export`.  
- **Raster** is required for `PDF` and `Export`.  
- **PDF** is required for `Export`.  
- **Layout** and **Screen** are prerequisites for `Preview`.  

**Unresolved Cases:**  
- Some components (e.g., `Layout`, `Screen`) may have overlapping dependencies not fully clarified by the trajectories.  
- The exact dependency hierarchy for `Print` and `Preview` is inferred from failures but not explicitly stated in the instructions.  

**Action Steps:**  
1. **Check Starting Stock:** Use `inspect` to confirm pre-installed components (e.g., `Runtime`).  
2. **Install Missing Prerequisites:** Follow the dependency chain:  
   - Always install `Runtime` first (if missing).  
   - Install `Glyph` next.  
   - Proceed to install dependencies specific to the target component (e.g., `Font`, `Text`, `Raster`, `PDF` for `Export`).  
3. **Install Target Component:** Only after all prerequisites are met.  
4. **Submit:** Use `submit_installation` when the required output is ready.  

**Counterexamples:**  
- Failing to install `Font` before `Export` (e.g., `CU10-R02`) results in `missing_processing_prerequisite`.  
- Installing `PDF` without `Raster` (e.g., `CU10-R10`) causes failure.  

**Key Insight:**  
Each component’s installation is irreversible and voids the image if prerequisites are unmet. Prioritize installing foundational components (`Runtime`, `Glyph`) first, then build up to the target output’s specific dependencies.