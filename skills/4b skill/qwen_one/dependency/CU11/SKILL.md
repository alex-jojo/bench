

**Skill: Install Components in Prerequisite Order**  
**Rules:**  
1. **Start with `install_runtime`** to unlock subsequent components.  
2. **Install components in sequence** (e.g., `glyph`, `font`, `layout`, `pdf`, etc.) to satisfy dependencies for the target.  
3. **Avoid installing the target component** until all prerequisites (e.g., `runtime`, `glyph`, `font`, etc.) are ready.  
4. **Check starting stock** for pre-installed components (e.g., `runtime_ready`) and skip redundant installations.  
5. **Submit only when the target is ready** (e.g., `export_ready`, `font_ready`, etc.).  

**Unresolved Cases:**  
- If the target requires non-linear dependencies (e.g., `text_ready` depends on `layout` but not `pdf`), the rule may need adjustment.  
- Conflicts between component order and starting stock (e.g., `runtime_ready` already present but other prerequisites missing).  

**Example:**  
For `export_ready`, install:  
`install_runtime` → `install_glyph` → `install_font` → `install_layout` → `install_pdf` → `install_export`.  

**Validation:**  
- Failed trajectories (e.g., CU11-R02, CU11-R04) failed due to missing prerequisites.  
- Successful trajectories (e.g., CU11-R01, CU11-R03) followed the sequence and submitted when the target was ready.  

**Apply:** Always install components in the order of dependencies, starting with `runtime`, and submit only when the target is fully ready.