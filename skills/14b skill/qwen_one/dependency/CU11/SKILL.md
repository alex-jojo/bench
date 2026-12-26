

### Reusable Skill: Component Installation Dependencies and Order

**Supported Rules and Applicability**  
1. **Runtime is a foundational prerequisite** for all components. Install it first if not already present in `starting_stock`.  
2. **Glyph and Font** are prerequisites for most higher-level components (e.g., Layout, PDF, Text, Raster, Screen, Preview). Install them after Runtime.  
3. **Layout** is required for **PDF** and **Screen**. Install Layout before these components.  
4. **PDF** is required for **Export** and **Screen**. Install PDF before these components.  
5. **Text** is required for **Raster** and **Print**. Install Text before these components.  
6. **Raster** is required for **Print**. Install Raster before Print.  
7. **Screen** is required for **Preview**. Install Screen before Preview.  

**Unresolved Alternatives**  
- Some dependencies (e.g., whether `Layout` is strictly required for `Screen` or if `PDF` alone suffices) are not fully resolved due to limited counterexamples.  
- The exact dependency chain for `Preview` (e.g., whether `Screen` or `PDF` is sufficient) remains ambiguous.  

**Key Actions**  
- Reuse existing components in `starting_stock` (e.g., `runtime_ready` if present).  
- Install only missing prerequisites in the correct order to avoid `missing_processing_prerequisite` errors.  
- Submit once all required outputs (e.g., `export_ready`, `preview_ready`) are present.  

**Example Workflow for Export**  
1. Install `Runtime` (if missing).  
2. Install `Glyph` and `Font`.  
3. Install `Layout`.  
4. Install `PDF`.  
5. Install `Export`.  
6. Submit.  

**Counterexample Handling**  
- If `Export` is installed before `PDF` (as in `CU11-R02`), the task fails due to missing prerequisites. Always verify dependencies via `inspect` if unsure.