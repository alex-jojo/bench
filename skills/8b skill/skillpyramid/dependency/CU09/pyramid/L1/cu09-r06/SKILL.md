---
name: dependency-cu09-cu09-r06
description: |
  Ensures prerequisite validation before component installation to maintain dependency order and prevent irreversible failures via reuse of validate-component-prerequisites
---

### Provisional Skill: Component Installation Dependency Order  
**Supported Rules:**  
1. **Prerequisite Validation:** [reuse skill: validate-component-prerequisites | when: prerequisites are required | provides: prerequisite validation]  
   Components must be installed in an order that satisfies dependencies. This skill delegates prerequisite validation to the canonical `validate-component-prerequisites` skill to ensure components are installed sequentially as foundational steps.  
2. **Single-Use Installation:** Installing a component that is already ready or lacks prerequisites voids the image. This was observed when `install_print` failed, leaving the image in an invalid state.  
3. **Resource Management:** Each installation consumes one work unit, and remaining calls decrease accordingly. The trajectory shows 11 work units initially, reducing to 6 after the failed `install_print`.  

**Unresolved Cases:**  
- **Print Dependency Uncertainty:** The failure of `install_print` rules out its installation without specific prerequisites (e.g., `layout_ready` or `text_ready`), but the exact dependency chain remains untested.  
- **Independent Installations:** While the trajectory reordered installations (e.g., `install_font` after `install_glyph`), the rules allow independent operations, but this case does not confirm if such reordering is universally valid.  

**Alternative Explanations:**  
- The failure could stem from a missing prerequisite (e.g., `raster_ready` or `preview_ready` not installed).  
- The `install_print` tool might require a prerequisite not listed in the provided tools (e.g., a custom component).  

**Applicability:** This skill applies to workflows requiring precise dependency ordering, but cannot guarantee success without testing all potential prerequisites for critical components like `install_print`.
