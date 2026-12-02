---
name: dependency-cu12-cu12-r06
description: |
  Skill: Targeted Component Installation with Dependency Awareness
---

### Skill: Targeted Component Installation with Dependency Awareness

**Supported Rules:**  
1. **Install Only Required Components:** Focus on the `required_output` (e.g., `glyph_ready`) and avoid installing unrelated components (e.g., `print_ready`) unless explicitly needed.  
2. **Dependency Checks:** Verify prerequisites for each installation. Installing a component without its dependencies voids the image and ends the order.  
3. **Reuse Supplied Outputs:** Leverage `starting_stock` (e.g., `runtime_ready`) to minimize redundant installations.  

**Applicability:**  
- Valid for work orders with a single `required_output` and no explicit dependency chains.  
- Assumes dependencies are explicitly listed in the `required_output` or inferred from the task title (e.g., "Glyph installation").  

**Unresolved Cases:**  
- **Untested Possibility:** Some components (e.g., `print_ready`) may depend on indirectly related outputs (e.g., `text_ready` or `layout_ready`). The evidence does not confirm or deny these dependencies.  
- **Rule Limitation:** The example does not establish a general "never install extra components" rule. Extra installations may be safe if dependencies are met.  

**Observations:**  
- The trajectory successfully installed `glyph_ready` but failed when attempting `print_ready` due to a voided candidate, confirming that missing prerequisites invalidate the image.  
- Installing `font_ready`, `layout_ready`, and `text_ready` was unnecessary for the task but did not trigger a failure, suggesting these components may have independent dependencies or the system tolerates their installation.  

**Conclusion:**  
Prioritize the `required_output` and explicitly check dependencies for each installation. Avoid assumptions about indirect dependencies, as they may lead to irreversible failures.
