

**Skill: Install Components in Dependency Order to Meet Required Output**  
**Rules:**  
1. **Runtime is a prerequisite for all components**. Install `install_runtime` first to ensure foundational readiness.  
2. **Install components in the order of `glyph`, `font`, `text`, `layout`, `pdf`, and finally the required output** (e.g., `export`, `font_ready`, etc.). This sequence ensures dependencies are met for the final output.  
3. **Submit only when all required outputs are ready**. Avoid redundant installations or missing prerequisites, which void the image.  

**Applicability:**  
- **Success Cases**: Follow the sequence `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_export` (for `export_ready`).  
- **Failure Cases**: Missing prerequisites (e.g., `install_export` without prior components) result in voided installations. Ensure all prior components are installed before the final output.  

**Unresolved Cases:**  
- **Component Dependencies**: Some components (e.g., `install_font`) may not strictly require all prior steps, but the sequence ensures no missing prerequisites.  
- **Starting Stock**: If `runtime_ready` is already present, skip `install_runtime` but still install subsequent components in order.  

**Example Workflow**:  
For `export_ready`:  
1. `install_runtime` (if not already present).  
2. `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`.  
3. `install_export`.  
4. `submit_installation` when all outputs are ready.  

**Key Insight**: Prioritize `runtime` and follow the component sequence to avoid voids and minimize calls.