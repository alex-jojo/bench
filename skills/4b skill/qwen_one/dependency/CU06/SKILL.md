

**Skill: Install Required Component with Prerequisite Checks**  
**Rules:**  
1. **Start with `install_runtime`** to ensure foundational components are available.  
2. **Install components in sequence** (e.g., `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, `install_export`) to satisfy dependencies for the target output.  
3. **Check available outputs** after each installation to confirm progress.  
4. **Submit** only when the **required output** is explicitly ready (`required_output` in `starting_stock` or produced by an `install_*` action).  
5. **Avoid installing redundant components** if they are already present or if prerequisites are missing (e.g., `install_export` fails if `runtime_ready` is not installed).  

**Unresolved Cases:**  
- **Dependency Chains:** Some components (e.g., `install_export`) may require additional prerequisites beyond `runtime_ready`, which are not explicitly defined in the trajectories.  
- **Alternative Paths:** Multiple valid installation orders exist (e.g., `install_font` before `install_glyph`), but the skill prioritizes a standardized sequence to minimize calls.  

**Example:**  
For `export_ready`, install `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`. Submit only when `export_ready` is confirmed.  

**Validation:**  
- **Success:** Trajectories like `CU06-R01` and `CU06-R03` succeed by following this sequence.  
- **Failure:** Trajectories like `CU06-R02` and `CU06-R04` fail due to missing prerequisites (e.g., `install_export` without `runtime_ready`).  

**Note:** This skill assumes `runtime_ready` is a universal prerequisite. Adjustments may be needed for cases where starting stock includes pre-installed components.