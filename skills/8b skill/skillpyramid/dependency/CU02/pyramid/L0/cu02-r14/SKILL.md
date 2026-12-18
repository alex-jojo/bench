---
name: dependency-cu02-cu02-r14
description: |
  Provisional Skill: Targeted Component Installation with Prerequisite Validation
---

### Provisional Skill: Targeted Component Installation with Prerequisite Validation

**Supported Rules:**  
1. **Install Only Required Components:** Focus on installing components explicitly needed for the `required_output` (e.g., `print_ready`). Avoid installing unrelated components (e.g., `preview_ready`) unless explicitly required by dependencies.  
2. **Prerequisite Validation:** Ensure all prerequisites for a component are met before installation. Installing a component with missing prerequisites voids the image and ends the order.  
3. **Reuse Supplied Outputs:** Leverage `starting_stock` (e.g., `runtime_ready`) to avoid redundant installations.  

**Applicability:**  
- Valid for work orders where the `required_output` is explicitly defined (e.g., `print_ready`).  
- Applicable when `starting_stock` includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing intermediate components (e.g., `preview_ready`) indirectly enable the required output (e.g., `print_ready`)? The evidence does not confirm or refute this.  
- **Evidence Rules Out:** Installing `preview_ready` was unnecessary for the task, as the failure occurred during its installation, and the required output (`print_ready`) was never installed.  

**Observations:**  
- The trajectory installed `glyph`, `raster`, `font`, and `text` components, which were not prerequisites for `print_ready`.  
- The failed `preview` installation highlighted the risk of installing non-essential components, which may consume work units and obscure the path to the required output.  
- The absence of `print_ready` in the final available outputs directly caused the task failure.  

**Preserved Alternatives:**  
- The sequence of installing non-essential components (e.g., `glyph`, `raster`) might have been a distraction from the critical step of installing `print_ready`.  
- The failure to validate prerequisites for `preview` (e.g., missing dependencies) could have been avoided with prior inspection.  

**Recommendation:** Prioritize the required output (`print_ready`) directly, validate its prerequisites, and avoid installing components unrelated to the task.
