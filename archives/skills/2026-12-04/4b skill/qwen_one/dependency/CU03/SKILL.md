

**Skill: Install Components in Order with Runtime Prerequisite**  
**Rules:**  
1. **Install `runtime_ready` first** if not already present, as it is a prerequisite for most components.  
2. **Install components sequentially** in the order: `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`, and `export_ready` (depending on the target output).  
3. **Submit** only when the **required_output** is explicitly `ready` in `available_outputs`.  
4. **Avoid installing components** if they are already `ready` or if prerequisites are missing (e.g., `export_ready` without prior components).  

**Applicability:**  
- This applies to all work orders requiring a specific component (e.g., `export_ready`, `font_ready`, etc.).  
- Prioritize `runtime_ready` as a foundational step.  
- Reorder independent installations (e.g., `install_text` before `install_layout`).  

**Unresolved Cases:**  
- Some trajectories (e.g., CU03-R02) fail due to missing prerequisites, highlighting the need to verify `available_outputs` before installation.  
- If `runtime_ready` is already present, skip reinstalling it.  

**Example:**  
For `export_ready`:  
- Install `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `export_ready` → `submit_installation`.  

**Validation:**  
- Ensure `available_outputs` include the required output before submission.  
- Use `inspect` to verify state if uncertain.