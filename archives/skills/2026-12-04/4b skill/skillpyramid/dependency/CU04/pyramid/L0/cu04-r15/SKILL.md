---
name: dependency-cu04-cu04-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
Install components in the sequence `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, and finally `install_raster` to achieve `raster_ready`. This sequence ensures all prerequisite components are available, allowing the final installation to succeed without voiding the image.  

**Observed Conditions:**  
- Each component installation is successful and adds its output to `available_outputs`.  
- The final `install_raster` step completes the required output (`raster_ready`), enabling `submit_installation` to finalize the work order.  
- The trajectory confirms that installing components in this order avoids irreversible failures and adheres to the "supplier-locked release" rule.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Installing components out of order (e.g., skipping `install_runtime` first) might still work if dependencies are met, but the trajectory does not test this.  
- **Ruled Out:** Installing a component already in `available_outputs` (e.g., `runtime_ready` again) would void the image, as per the "single-use installation" rule.  

**Alternative Explanations:**  
- The sequence may reflect a dependency chain (e.g., `runtime` is a prerequisite for `glyph`, which is needed for `font`, etc.), but this is not explicitly stated in the rules.  
- The final submission could rely on `raster_ready` being the only required output, even if other components are installed as intermediates.  

**Key Rule:**  
Install components in a verified order to ensure all prerequisites are met, avoiding irreversible failures.
