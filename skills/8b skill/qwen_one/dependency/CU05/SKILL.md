

### Reusable Skill: Installation Dependency Chain for Component Readiness

**Rules:**
1. **Prerequisite Order**: Install components in the sequence:  
   `Runtime → Glyph → Font → Text → Layout → PDF → Target Component`  
   (e.g., `Export`, `Font`, `Glyph`, etc.).  
   - **Runtime** is always the first step.  
   - Subsequent components depend on all prior ones in the chain.  

2. **Skip Existing Components**: If a component is already present in `starting_stock` or previously installed, skip it.  
   - Example: If `runtime_ready` is already available, bypass `install_runtime`.  

3. **Validate Prerequisites**: Ensure all dependencies for the target component are installed before attempting to install it.  
   - **Failure Condition**: If a prerequisite is missing (e.g., `Font` required for `Export`), the installation will fail.  

4. **Independent Installations**: Reorder non-dependent steps (e.g., `install_preview` or `install_raster`) if they do not affect the target component’s prerequisites.  

5. **Submission**: Submit only after all required outputs (e.g., `export_ready`, `font_ready`) are installed.  

**Unresolved Cases**:  
- **Ambiguity in Dependencies**: Some components (e.g., `Preview`, `Raster`) may have non-linear dependencies not covered by the core chain.  
- **Starting Stock Variations**: Cases where starting stock includes components outside the core chain (e.g., `runtime_ready` + `Glyph`) may require additional checks.  

**Example Application**:  
For `Export` installation:  
1. Install `Runtime` (if not present).  
2. Install `Glyph`, `Font`, `Text`, `Layout`, `PDF` sequentially.  
3. Install `Export`.  
4. Submit.  

**Failure Mitigation**:  
- Use `inspect` to verify available outputs before installing the target component.  
- Avoid installing the target component if any prerequisite is missing.  

This skill ensures minimal calls by prioritizing prerequisites and reusing existing components, avoiding irreversible failures.