---
name: dependency-cu12-cu12-r08
description: |
  Provisional Skill: Dependency-Aware Minimal Installation
---

### Provisional Skill: Dependency-Aware Minimal Installation

**Supported Rules:**  
- Install only components strictly required for the `required_output`.  
- Avoid installing components with unverified prerequisites, as they may trigger irreversible failures.  
- Reuse existing outputs (e.g., `runtime_ready` in this case) to minimize calls.  

**Applicability:**  
In this case, the `layout_ready` target required installing `layout`, but the trajectory erroneously included `glyph`, `font`, `text`, and `raster`, which were not prerequisites. The failure at `install_preview` confirmed that unneeded components may introduce missing prerequisites (e.g., `preview` likely depends on uninstalled or incompatible tools).  

**Unresolved Cases:**  
- The exact dependencies for `layout_ready` (e.g., whether `glyph` or `font` are required) are unclear. The trajectory’s success up to `layout_ready` suggests they were not strictly necessary, but this cannot be confirmed without further evidence.  
- Alternative explanations: `glyph`, `font`, or `text` might have been required for a different `required_output`, but this task’s goal was solely `layout_ready`.  

**Observations:**  
- Installing `layout` succeeded, but installing `preview` failed due to a missing prerequisite, indicating that `preview` depends on unmet conditions (not directly related to `layout`).  
- The `runtime_ready` starting stock was reused correctly, avoiding redundant work.  

**Preserved Alternatives:**  
- Other components (e.g., `export`, `print`) were not tested and may or may not be prerequisites for `layout`.  
- The failure at `preview` does not rule out other dependencies for `layout`, but the evidence does not support their necessity here.
