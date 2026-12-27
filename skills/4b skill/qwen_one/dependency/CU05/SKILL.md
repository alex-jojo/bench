

**Skill: Install Required Components in Order of Availability, Submit on Success**  

**Rules:**  
1. **Install Missing Components:** For each work order, identify all components not already present in `available_outputs` (including those from `starting_stock`). Install them in any order, ensuring no component is reinstalled if already ready.  
2. **Avoid Prerequisite Violations:** If a component is installed without its prerequisites (e.g., `export_ready` requiring `runtime_ready`), the installation fails. Ensure all dependencies are met before installing a component.  
3. **Submit When Ready:** Once the `required_output` is in `available_outputs`, submit the installation.  

**Applicability:**  
- **Success Cases:** Trajectories like `CU05-R01` and `CU05-R03` succeeded by installing all missing components (e.g., `runtime_ready`, `glyph_ready`, `font_ready`, etc.) in sequence, then submitting.  
- **Failure Cases:** Trajectories like `CU05-R02` failed because `export_ready` required prior installations (e.g., `runtime_ready`, `glyph_ready`, `font_ready`, etc.) that were not completed.  

**Unresolved Cases:**  
- **Dependency Ambiguity:** Some components (e.g., `export_ready`) may implicitly depend on others (e.g., `runtime_ready`, `glyph_ready`), but the problem does not explicitly define these relationships.  
- **Work Unit Constraints:** Installing components consumes work units, which may limit the number of installations if units are exhausted.  

**Action Steps:**  
- Use `inspect` to check `available_outputs` and `episode_completed_operations`.  
- Install components not in `available_outputs` in any order (e.g., `install_runtime`, `install_glyph`, etc.).  
- Submit when `required_output` is in `available_outputs`.  

**Example:**  
For `CU05-R01`, install `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`, and finally `export_ready`, then submit.  

**Note:** This skill assumes that all components are installable in any order unless explicitly blocked by prerequisites (e.g., missing work units or invalid dependencies).