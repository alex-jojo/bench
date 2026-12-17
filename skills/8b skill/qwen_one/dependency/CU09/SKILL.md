

### Skill: Installation Dependency Chain for Target Component

**Supported Rules:**
1. **Runtime First:** Always install `runtime_ready` first, as it is a prerequisite for all components.  
2. **Sequential Dependencies:** Install components in the order: `glyph`, `font`, `layout`, `pdf`, `text`, `screen`, `raster`, `preview`, `print`, `export`, and `layout`/`text`/`pdf` as needed.  
3. **Prerequisite Check:** Before installing the target component (e.g., `export_ready`), ensure all dependencies (e.g., `font`, `layout`, `pdf`) are installed.  
4. **Skip Existing Components:** If a component is already present in `starting_stock` or previously installed, skip it to avoid redundant steps.  
5. **Submit Only When Ready:** Submit after installing all required components for the target output.  

**Unresolved Cases:**  
- If the target component has multiple dependency paths (e.g., `export` might require `pdf` or `layout`), the skill assumes `pdf` is the primary prerequisite based on successful trajectories.  
- If a component is missing from the dependency chain (e.g., `text` for `preview`), the skill does not explicitly handle this, as it depends on the target's specific requirements.  

**Applicability:**  
This skill applies to all work orders requiring a single target component (e.g., `export_ready`, `font_ready`). It ensures dependencies are met to avoid `missing_processing_prerequisite` failures.  

**Example:**  
For `export_ready`, install `runtime`, `glyph`, `font`, `layout`, `pdf`, then `export`. Skip existing components like `runtime` if already present. Submit only after all steps.