

**Skill: Sequential Component Installation with Runtime Dependency**  
**Applicability:** Install required components in a sequence starting with `runtime_ready`, followed by other components, and finalize with the target output. Avoid installing the target component prematurely without all prerequisites.  

**Rules:**  
1. **Runtime First:** Always install `runtime_ready` first, as it is a foundational prerequisite for most components.  
2. **Ordered Installation:** Install components in a sequence that builds toward the target output (e.g., `glyph_ready`, `font_ready`, `text_ready`, etc.).  
3. **Finalize with Target:** Install the required output (e.g., `export_ready`, `font_ready`) only after all necessary components are installed.  
4. **Avoid Premature Installation:** If the target component is already in the available outputs (e.g., `runtime_ready`), skip redundant steps.  

**Unresolved Cases:**  
- **Missing Prerequisites:** If the target component fails due to missing dependencies (e.g., `install_export` in CU01-R02), ensure all prior components (e.g., `layout_ready`, `pdf_ready`) are installed before attempting the target.  
- **Independent Installations:** Some components (e.g., `install_raster`, `install_screen`) may be reordered independently if they do not depend on others.  

**Counterexamples:**  
- **CU01-R02:** Failed to install `export_ready` directly after `glyph_ready` because `runtime_ready` was already present but other prerequisites were missing.  
- **CU01-R04:** Attempted to install `pdf_ready` before `layout_ready`, causing a failure.  

**Action:**  
- Use `inspect` to verify available outputs and prerequisites before installing.  
- Submit only when all required outputs are `ready`.  

**Supported by:**  
- Successful trajectories (CU01-R01, CU01-R03, CU01-R05, etc.) where components were installed in sequence starting with `runtime_ready`.  
- Failed trajectories (CU01-R02, CU01-R04) highlighting the need for prerequisite checks.