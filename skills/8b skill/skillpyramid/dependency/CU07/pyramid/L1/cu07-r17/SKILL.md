---
name: dependency-cu07-cu07-r17
description: |
  Sequential Component Installation for Screen Readiness with Shared Runtime-Glyph Sequence
---

# Sequential Component Installation for Screen Readiness  
**Supported Rules:**  
1. **Dependency Order:** Install components in the sequence `runtime`, `glyph`, `font`, `text`, `layout`, `screen` before submission. This order aligns with the observed trajectory where each step progressively unlocks prerequisites for subsequent installations.  
2. **Minimal Installation:** Only install components explicitly required for `screen_ready`, avoiding unnecessary steps. The trajectory demonstrates installing exactly the components needed for the target output.  
3. **Resource Management:** Use remaining work units efficiently. The example used 6 work units (initial 11 → final 5), adhering to the constraint of minimizing calls.  

**Unresolved Cases:**  
- **Alternative Orders:** While the observed sequence succeeded, the common instructions permit reordering independent installations. Other sequences (e.g., installing `layout` before `text`) might also work if dependencies are met, but this requires further testing.  
- **Prerequisite Validation:** The trajectory assumes no hidden dependencies between components. If a component like `layout` depends on `text`, the observed order is valid, but this could vary across instances.  

**Evidence Rules Out:**  
- Installing `screen` without prior components (e.g., skipping `layout` or `font`) would fail, as the trajectory’s success depends on incremental installation of prerequisites.  

**Preserved Alternatives:**  
- The skill does not claim this order is the only valid one but highlights its efficacy in this case. Other sequences may be valid if they meet the same dependency and resource constraints.

## Workflow  
1. [reuse skill: runtime-glyph-installation | when: installing runtime and glyph | provides: runtime_ready and glyph_ready]  
2. Install `font_ready` using `install_font` after confirming `glyph_ready` is available.  
3. Install `text_ready` using `install_text` after confirming `font_ready` is available.  
4. Install `layout_ready` using `install_layout` after confirming `text_ready` is available.  
5. Install `screen_ready` using `install_screen` after confirming `layout_ready` is available.  

## Verification  
- Confirm `runtime_ready` and `glyph_ready` from the reused skill, plus `font_ready`, `text_ready`, `layout_ready`, and `screen_ready` are all present in `available_outputs`.  
- Ensure no irreversible failures occurred during installation.  

## Constraints / Guardrails  
- This sequence is critical for tasks requiring `glyph_ready` or `text_ready` dependencies.  
- Installing `glyph_ready` without `runtime_ready` voids the image (per observed failures).  
- Do not reorder steps; `runtime` must precede `glyph`, and subsequent components must follow their dependencies.
