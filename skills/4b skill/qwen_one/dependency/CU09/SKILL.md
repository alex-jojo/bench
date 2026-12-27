

**Skill: Install Required Components in Prerequisite Order and Submit**  
**Applicable Rules:**  
1. **Install runtime first** as a foundational prerequisite for most components.  
2. **Install components sequentially** based on dependencies:  
   - `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `pdf_ready` → `export_ready` (for Export target).  
   - `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` (for Text target).  
   - `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `screen_ready` (for Screen target).  
3. **Skip already available components** (e.g., `runtime_ready` in starting stock).  
4. **Submit only when all required outputs are ready** (e.g., `export_ready` for Export).  

**Unresolved Cases:**  
- **Component dependencies** for non-Export/Text/Screen targets (e.g., `print_ready`, `preview_ready`) are unclear from trajectories.  
- **Prerequisite order** for components like `install_print` or `install_preview` is not explicitly defined in successful cases.  

**Observations:**  
- Successful trajectories (e.g., CU09-R01, CU09-R03) install `runtime_ready` first, then build dependencies incrementally.  
- Failed cases (e.g., CU09-R02, CU09-R04) fail due to missing prerequisites (e.g., `export_ready` requires `pdf_ready`, which requires `layout_ready`).  
- **`runtime_ready`** is universally a prerequisite for all components, as seen in starting stocks and installation sequences.  

**Action Plan:**  
- Always start with `install_runtime` if not already available.  
- Install components in the order of `runtime → glyph → font → layout → pdf → export` for Export targets.  
- Submit only after all required outputs are in `available_outputs`.  
- Avoid reinstalling components already ready (e.g., `runtime_ready`).  

**Example Workflow for Export Target:**  
1. `install_runtime` (if not available).  
2. `install_glyph`, `install_font`, `install_layout`, `install_pdf`.  
3. `install_export`.  
4. `submit_installation`.  

This skill ensures minimal calls by leveraging existing components and adhering to dependency chains observed in successful trajectories.