

**Skill: Install Components in Prerequisite Order with Runtime First**  
**Rules:**  
1. **Start with `install_runtime`** as it is a prerequisite for most components (observed in all successful trajectories).  
2. **Install components in sequence**: `install_glyph` → `install_font` → `install_layout` → `install_pdf` → `install_export` (for Export target), or similar sequences for other targets (e.g., `install_text` for Text).  
3. **Check starting stock**: If `runtime_ready` is already present, skip `install_runtime` (as in CU11-R02, but this failed due to missing prerequisites).  
4. **Submit only when all required outputs are ready** (e.g., `export_ready` for Export, `text_ready` for Text).  
5. **Avoid installing missing prerequisites**: Failing to install required components (e.g., `install_export` without prior steps) voids the order (observed in CU11-R02, CU11-R04).  

**Unresolved Cases:**  
- If starting stock includes non-runtime components (e.g., `runtime_ready`), ensure they are prerequisites for the target.  
- Multiple component sequences may exist (e.g., `install_layout` vs. `install_screen`), but trajectories prioritize runtime-first sequences for success.  

**Applicability:**  
- Use this skill for work orders requiring `export_ready`, `font_ready`, `glyph_ready`, `layout_ready`, `pdf_ready`, `text_ready`, `screen_ready`, or `print_ready`.  
- Always inspect available outputs (via `inspect`) to confirm prerequisites before installing the target.