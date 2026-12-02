

**Skill: Sequential Component Installation with Prerequisite Checks**  
**Applicable Rules:**  
1. **Install `runtime_ready` first** as a foundational prerequisite for all subsequent components.  
2. **Install components in a fixed order** (runtime → glyph → font → layout → pdf → export → preview → print → raster → screen → text) to ensure dependencies are met.  
3. **Submit only when the required output is ready** and all prior components in the sequence are installed.  
4. **Avoid redundant installations** if a component is already available (e.g., `runtime_ready` in starting stock).  

**Unresolved Cases:**  
- **Order flexibility**: If a work order requires a non-linear component (e.g., `preview_ready`), does the sequence still strictly follow the fixed order?  
- **Prerequisite conflicts**: If a component is already installed but not in the required sequence (e.g., `layout_ready` missing), does the system allow skipping steps?  

**Observations from Trajectories:**  
- **Success**: All trajectories with `runtime_ready` first and full sequence installation succeeded.  
- **Failure**: Cases skipped prerequisites (e.g., `export_ready` without `pdf_ready`) or attempted installations on missing prerequisites (e.g., `install_export` without `layout_ready`).  

**Example Rule Application**:  
For a work order requiring `export_ready`:  
- Install `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `pdf_ready` → `export_ready`.  
- Submit only after all steps are completed.  

**Key Constraint**:  
Installation is single-use; reinstalling a component already ready voids the image. Always verify availability before installing.