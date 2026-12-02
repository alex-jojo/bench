

**Skill: Install Components in Sequential Order with Runtime First**  
**Rules:**  
1. **Start with `install_runtime`** to ensure foundational readiness.  
2. **Install other components in any order** (e.g., `install_glyph`, `install_font`, etc.) unless explicitly blocked by prerequisites.  
3. **Install the required_output last** to guarantee all dependencies are met.  
4. **Avoid reinstallation of already-ready components** (e.g., `runtime_ready` if pre-existing).  
5. **Submit only when all required outputs are ready** (e.g., `export_ready`, `font_ready`, etc.).  

**Applicability:**  
- **Success Cases:** Followed the pattern of installing `runtime` first, then other components, ending with the required output (e.g., `CU10-R01`, `CU10-R03`, `CU10-R05`).  
- **Failure Cases:** Failed when attempting to install the required output without prior components (e.g., `CU10-R02`, `CU10-R04`).  

**Unresolved Cases:**  
- Some components (e.g., `pdf_ready`, `print_ready`) may require additional prerequisites not explicitly tracked in the trajectories.  
- The order of non-runtime components (e.g., `install_glyph` vs. `install_font`) may vary without clear dependencies.  

**Example Workflow:**  
```  
install_runtime → install_glyph → install_font → install_text → ... → install_required_output → submit_installation  
```  
**Note:** Always inspect (`inspect`) if the required output is not yet ready or if prerequisites are unclear.