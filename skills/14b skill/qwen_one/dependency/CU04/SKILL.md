

### Reusable Skill: Component Installation Dependency Chain

**Rule**:  
Each component installation depends on a sequential chain of prerequisites. To install a target component (e.g., `export_ready`, `pdf_ready`), all preceding components in its dependency chain must be installed first. The core dependency hierarchy is:  
`runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `export_ready`, `raster_ready`, `print_ready`.  
For `preview_ready`, the chain is `runtime_ready` → `glyph_ready` → `screen_ready` → `preview_ready`.  

**Applicability**:  
- **Required Output**: Identify the target component (e.g., `export_ready`) and its dependency chain.  
- **Starting Stock**: Check if any components in the chain are already present (e.g., `runtime_ready`).  
- **Installation Order**: Install missing components in the correct sequence. For example, to install `export_ready`, ensure `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf` are installed first.  

**Unresolved Cases**:  
- Some components (e.g., `screen_ready`, `preview_ready`) branch off the main chain. Ensure these are installed after their specific prerequisites (e.g., `screen_ready` requires `runtime` and `glyph`).  
- Counterexamples: Attempting to install `export_ready` without `pdf_ready` (e.g., CU04-R02) or `pdf_ready` without `layout_ready` (e.g., CU04-R10) results in failure.  

**Action Plan**:  
1. Use `inspect` to verify available outputs and prerequisites.  
2. Install missing components in the required sequence.  
3. Submit only when the target component and all its dependencies are ready.  

**Example**:  
For `export_ready`:  
- If `runtime_ready` is missing, install it.  
- Install `glyph`, `font`, `text`, `layout`, `pdf` in sequence.  
- Finally, install `export_ready` and submit.  

This approach minimizes calls and avoids irreversible failures by adhering to dependency chains.