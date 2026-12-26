

### Reusable Skill for Component Installation

**Rule Summary**  
Each component installation has prerequisite dependencies that must be installed in a specific order. The base requirement is **Runtime**, which must be installed first if not already present. Subsequent components depend on earlier ones in a hierarchical chain. Install only the required dependencies for the target output, then submit.

**Applicable Rules**  
1. **Runtime First**: Always install `Runtime` before any other component unless it is already present in the starting stock.  
2. **Dependency Chain**:  
   - **Glyph** → Requires `Runtime`.  
   - **Font** → Requires `Glyph` and `Runtime`.  
   - **Layout** → Requires `Font` and `Glyph`.  
   - **PDF** → Requires `Layout`, `Font`, `Glyph`, and `Runtime`.  
   - **Raster** → Requires `PDF`, `Layout`, `Font`, `Glyph`, and `Runtime`.  
   - **Text** → Requires `Font` and `Glyph`.  
   - **Screen** → Requires `Text`, `Font`, `Glyph`, and `Runtime`.  
   - **Preview** → Requires `Screen`, `Text`, `Font`, `Glyph`, and `Runtime`.  
   - **Export** → Requires `PDF`, `Layout`, `Font`, `Glyph`, and `Runtime`.  
   - **Print** → Requires `Raster`, `PDF`, `Layout`, `Font`, `Glyph`, and `Runtime`.  

3. **Install Order**: Follow the dependency chain sequentially (e.g., `Runtime` → `Glyph` → `Font` → `Layout` → `PDF` → `Export`). Independent components (e.g., `Text` and `Screen`) can be installed in parallel if their dependencies are met.  

4. **Submission**: Submit only when the target output (e.g., `export_ready`, `font_ready`) is ready and all dependencies are installed.  

**Unresolved Cases**  
- **Parallel Installation**: While dependencies are enforced, it is unclear if independent components (e.g., `Text` and `Screen`) can be installed in any order as long as their prerequisites are met. Examples show sequential installation but do not confirm parallel validity.  
- **Redundant Installs**: If a component is already present (e.g., `Runtime` in starting stock), skipping it may save work units, but the rules do not explicitly permit this.  

**Example Workflow**  
For `export_ready`:  
1. Install `Runtime` (if not present).  
2. Install `Glyph`, `Font`, `Layout`, `PDF` in sequence.  
3. Install `Export`.  
4. Submit.  

**Counterexamples**  
- Failing to install `Layout` before `PDF` (e.g., CU09-R10) results in `missing_processing_prerequisite`.  
- Installing `Export` without `PDF` (e.g., CU09-R02) causes failure.  

This skill ensures minimal calls by avoiding redundant installations and adhering to dependencies.