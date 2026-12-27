

**Skill: Component Installation with Prerequisite Checking**  
**Rules:**  
1. **Install runtime first** as a foundational prerequisite for most components.  
2. **Install components in sequence** (e.g., `runtime` → `glyph` → `font` → `text` → `layout` → `pdf` → `export`) to ensure dependencies are met.  
3. **Use `inspect` to verify available outputs** before installing new components, ensuring no missing prerequisites.  
4. **Avoid reinstalling already ready components** (e.g., `runtime_ready`); attempting to install a component that is already ready voids the image.  
5. **Submit only when all required outputs are ready** (e.g., `export_ready` for the target).  

**Unresolved Cases:**  
- Some components (e.g., `preview_ready`, `screen_ready`) may require additional prerequisites not explicitly listed in trajectories.  
- Conflicts arise when multiple components are installed in parallel (e.g., `install_pdf` in CU03-R04 failed due to missing `layout_ready`).  

**Example Workflow:**  
- Start with `install_runtime`.  
- Progress to `install_glyph`, `install_font`, `install_text`, etc., in order.  
- Use `inspect` to confirm available outputs before finalizing the target component.  
- Submit only after all required outputs (e.g., `export_ready`) are ready.  

**Counterexamples:**  
- Attempting to install `export_ready` without prior `runtime_ready` (CU03-R02) fails due to missing prerequisites.  
- Installing `pdf_ready` without `layout_ready` (CU03-R04) voids the image.  

**Key Action:** Always validate prerequisites via `inspect` and follow the sequence of foundational components (e.g., `runtime`) before advancing to target components.