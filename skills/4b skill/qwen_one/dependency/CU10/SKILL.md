

**Skill: Install Runtime First, Then Required Components, Finally Target**  
**Applicability**:  
- Install `runtime_ready` first as a foundational prerequisite for all components.  
- Install other components in any order (e.g., `glyph`, `font`, `text`, etc.) to ensure dependencies are met.  
- Install the **target component** (e.g., `export_ready`, `font_ready`, etc.) **last** after all required prerequisites are satisfied.  

**Rules**:  
1. **Runtime First**: Always install `runtime_ready` first to unlock subsequent installations.  
2. **Component Order**: Install non-target components in any sequence (e.g., `glyph`, `font`, `text`, `raster`, etc.) to avoid missing prerequisites.  
3. **Target Last**: Only install the target component (e.g., `export_ready`) after all required components are ready.  

**Unresolved Cases**:  
- If the target requires specific components (e.g., `export_ready` depends on `pdf_ready`), ensure those are installed before the target.  
- If a component is already present (e.g., `runtime_ready` in starting stock), skip reinstallation.  

**Example**:  
For `export_ready`, install:  
1. `runtime_ready`  
2. `glyph_ready`, `font_ready`, `text_ready`, `raster_ready`, `pdf_ready`  
3. `export_ready`  

**Failure Avoidance**:  
- Do not install the target without all required components.  
- Use `inspect` to verify available outputs and prerequisites before installation.  

This skill balances minimal calls by prioritizing runtime and ensuring all dependencies are met before the final target installation.