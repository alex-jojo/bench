

**Skill: Install Required Component with Prerequisites and Submit**  
**Rules:**  
1. **Start with `install_runtime`** if not already available (prerequisite for most components).  
2. **Install components in sequence** (e.g., `install_glyph`, `install_font`, `install_text`, etc.) to build dependencies, ensuring no component is installed if already ready or missing prerequisites.  
3. **Submit when the required output is ready** (e.g., `export_ready`, `font_ready`, etc.) after all necessary installations.  
4. **Avoid installing components** that are already available or require unmet prerequisites (e.g., `install_export` in CU02-R02 failed due to missing prerequisites).  

**Applicability:**  
- Use this skill for work orders requiring specific components (e.g., `export_ready`, `font_ready`).  
- Prioritize `install_runtime` first, then install other components in a sequence that ensures dependencies are met.  
- Submit only when all required outputs are ready, avoiding invalid installations.  

**Unresolved Cases:**  
- Some components (e.g., `install_pdf`) may fail if prerequisites are not met, as seen in CU02-R04.  
- Order of non-runtime components may vary based on specific requirements, but `install_runtime` is universally required.  

**Example Workflow:**  
1. `install_runtime` → 2. `install_glyph` → 3. `install_font` → ... → 4. Submit when `required_output` is ready.  

This skill ensures minimal calls by reusing available outputs and adhering to dependency rules.