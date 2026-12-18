---
name: dependency-cu02-cu02-r16
description: |
  Provisional Skill: Prioritize Required Output and Validate Dependencies
---

### Provisional Skill: Prioritize Required Output and Validate Dependencies  
**Supported Rules:**  
1. **Install the required output first** (e.g., `raster_ready`) if it is not already present in `starting_stock`.  
2. **Check dependencies** before installing components: If an installation fails due to a missing prerequisite, re-evaluate the sequence to ensure all prerequisites for the required output are met.  
3. **Avoid installing unrelated components** (e.g., `print_ready`) when the required output (e.g., `raster_ready`) is unmet, as this may waste work units and void the image.  

**Observations Established:**  
- The trajectory failed because `install_print` triggered a `missing_processing_prerequisite`, likely due to unmet dependencies (e.g., `raster_ready` or other components).  
- `raster_ready` was never installed, despite being the required output.  
- The sequence installed non-essential components (`glyph`, `font`, `text`, `layout`, `screen`) before addressing the required output, leading to inefficiency and failure.  

**Untested Possibility vs. Ruled Out Cases:**  
- **Untested:** Installing `raster_ready` first might have resolved dependencies for subsequent steps (e.g., `print_ready` or others).  
- **Ruled Out:** The attempt to install `print_ready` was invalid due to unmet prerequisites, confirming that components must be installed in dependency-respecting order.  

**Alternative Explanations:**  
- The failure could stem from `raster_ready` having unmet prerequisites (e.g., `layout_ready` or `screen_ready`), which were not validated before installation.  
- The order of installing non-essential components may have inadvertently invalidated the image, as installation is single-use.  

**Key Takeaway:** Always verify prerequisites for the required output before installing other components. Prioritize the target output to avoid voiding the image and wasting resources.
