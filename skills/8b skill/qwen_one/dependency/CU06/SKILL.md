

### Skill: Component Installation Dependency Chain

**Supported Rules:**  
1. **Prerequisite Order**: Install components in the sequence: `runtime → glyph → font → text → layout → pdf → export` (or relevant subset for target component).  
2. **Dependency Check**: Verify available outputs before installing a component. If prerequisites are missing, install them in order.  
3. **Independent Installations**: Reuse existing components (e.g., `runtime_ready` from starting stock) to avoid redundant steps.  
4. **Submission Condition**: Submit only when all required outputs (e.g., `export_ready`) are present.  

**Applicability:**  
- For tasks requiring `export_ready`, `font_ready`, `layout_ready`, or other components with defined dependency chains.  
- When starting stock includes partial prerequisites (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- **Ambiguity in Prerequisites**: Some components (e.g., `print_ready`, `preview_ready`) may have unobserved dependencies.  
- **Optional Components**: Cases like `screen_ready` or `raster_ready` may require additional steps not inferred from the data.  

**Example Workflow:**  
1. Install `runtime` (always first).  
2. Install `glyph` (required for most components).  
3. Install `font`, `text`, `layout`, `pdf` (in order for `export` or `pdf`).  
4. Install target component (e.g., `export`).  
5. Submit when all required outputs are available.  

**Failure Prevention:**  
- Avoid installing a component without its prerequisites (e.g., `export` without `pdf`).  
- Use `inspect` to confirm available outputs before proceeding.  

This skill ensures minimal steps by prioritizing dependencies and reusing existing components, avoiding invalid actions and premature submissions.