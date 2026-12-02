

**Skill: Install Required Components in Prerequisite-Order**  
**Rules:**  
1. **Install Missing Prerequisites First:** Always install components that are prerequisites for the target output before attempting to install the target. Prerequisites are inferred from the sequence of successful installations in trajectories (e.g., `export_ready` requires `font_ready`, `text_ready`, etc.).  
2. **Reuse Available Outputs:** Only install components that are not already ready (`available_outputs`). Avoid installing components that are already present.  
3. **Avoid Missing Prerequisites:** If a component cannot be installed due to missing prerequisites (e.g., `install_export` fails in CU07-R02), the task fails. Ensure all dependencies are met before installing the target.  
4. **Minimize Calls:** Install only the necessary components to achieve the required output, avoiding redundant or unnecessary installations.  

**Unresolved Cases:**  
- **Dependency Hierarchy:** The exact prerequisite relationships between components (e.g., whether `runtime_ready` is a prerequisite for all others) are not explicitly defined in the task context, requiring inference from successful trajectories.  
- **Order Ambiguity:** Some components (e.g., `install_pdf`) may have overlapping dependencies, leading to multiple valid installation orders.  

**Example:**  
For `export_ready`, install `font_ready`, `text_ready`, `layout_ready`, and other inferred prerequisites before installing `export_ready`.  

**Apply:** Use `inspect` to check `available_outputs`, then install missing components in an order that satisfies all prerequisites for the target output. Submit when all required outputs are ready.