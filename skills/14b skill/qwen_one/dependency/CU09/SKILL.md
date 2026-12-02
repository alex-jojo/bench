

### Reusable Skill: Component Installation Order and Dependencies

**Rule:**  
To successfully install a component, ensure all prerequisite components are installed in a specific order. The base requirement is **Runtime**, followed by **Glyph**, then **Font**. Additional components (e.g., Layout, PDF, Export, Text, Screen, Preview, Raster, Print) require their own dependencies, which must be installed in the order observed in successful trajectories. If a component is already present in the starting_stock, skip it.

**Applicability:**  
- **Runtime** must be installed first if not already present.  
- **Glyph** and **Font** are prerequisites for most components.  
- Specific dependencies for advanced components (e.g., Export requires PDF, Layout, Font, Glyph, Runtime; Print requires Raster, PDF, Layout, Font, Glyph, Runtime) must be installed in the order observed in successful cases.  

**Unresolved Cases:**  
- Some components (e.g., Preview, Screen) depend on **Text** or **Screen**, which themselves depend on **Font** and **Glyph**. The exact dependency hierarchy for less common components (e.g., Raster, Print) may vary, requiring inspection of available_outputs to confirm prerequisites.  
- If a component's dependencies are not explicitly listed in the rules, use the `inspect` tool to verify available_outputs before attempting installation.  

**Example Workflow:**  
1. Check starting_stock for pre-existing components (e.g., Runtime).  
2. Install missing prerequisites in the order: Runtime → Glyph → Font → [component-specific dependencies].  
3. Submit once the required_output is ready.  

**Counterexamples:**  
- Failing to install **Font** before **Layout** (as in CU09-R02) causes Export to fail.  
- Installing **Print** without **Raster** or **PDF** (as in CU09-R14) results in a prerequisite error.  

**Action:** Always install dependencies in the order observed in successful trajectories to avoid irreversible failures.