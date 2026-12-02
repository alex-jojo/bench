

**Skill: Install Components in Required Order with Runtime First**  
**Applicable Rules:**  
1. **Install Runtime First:** Always install the `runtime_ready` component first, as it is a prerequisite for all other components.  
2. **Install Target Last:** The required output (e.g., `export_ready`, `font_ready`, etc.) must be installed after all other components that were installed in the successful trajectories.  
3. **Reuse Available Outputs:** If a component is already available (e.g., `runtime_ready` in starting stock), skip reinstallation.  
4. **Check Prerequisites:** Ensure all components required for the target are installed before attempting to install the target.  
5. **Submit When Ready:** Submit the work order only when the required output is fully installed and no further actions are needed.  

**Unresolved Cases:**  
- **Order of Non-Runtime Components:** The order of components like `glyph_ready`, `font_ready`, or `text_ready` varies across trajectories. This flexibility is allowed as long as the target is installed last.  
- **Missing Prerequisites:** If a component is installed without its prerequisites (e.g., `install_export` without `runtime_ready`), the action voids the image.  

**Example Workflow:**  
- For `export_ready`: Install `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`, then `export_ready`.  
- For `font_ready`: Install `runtime_ready`, `glyph_ready`, then `font_ready`.  

**Key Insight:**  
The skill ensures that `runtime_ready` is always installed first, and the target component is the final step, leveraging reusable patterns from successful trajectories.