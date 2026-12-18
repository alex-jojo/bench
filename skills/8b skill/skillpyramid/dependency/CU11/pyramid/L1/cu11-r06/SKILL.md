---
name: dependency-cu11-cu11-r06
description: |
  Skill: Component Installation Dependency Management with Sequential Foundation
---

### Skill: Component Installation Dependency Management with Sequential Foundation  
**Supported Rules**:  
1. **Prerequisite Validation**: Install components only after confirming all required prerequisites are met (e.g., `print_ready` may depend on `layout_ready` or `text_ready`).  
2. **Order Sensitivity**: Independent installations can be reordered, but dependencies must be resolved before attempting to install a component (e.g., `print_ready` failed due to an unmet prerequisite).  
3. **Resource Availability**: Check `available_outputs` before installation to avoid voiding the image (e.g., `print_ready` was attempted without its required dependency).  

**Applicability**:  
- Validates when components like `print_ready` fail due to missing prerequisites (e.g., `layout_ready` or `text_ready` not being installed).  
- Rules out installing `print_ready` without confirming its dependencies (e.g., `layout_ready` was installed, but another component like `raster_ready` or `screen_ready` may have been required).  

**Unresolved Cases**:  
- The exact prerequisite for `print_ready` is unclear (could be a hidden dependency or an unlisted component).  
- The failure does not establish a universal rule for `print_ready` but highlights the necessity of dependency checks.  

**Observations**:  
- `print_ready` installation failed at step 5 with `missing_processing_prerequisite`, despite `layout_ready`, `text_ready`, and other components being available.  
- The task failed to meet the goal of delivering `glyph_ready` due to the failed installation, but `glyph_ready` was already installed in step 1.  

**Preserved Alternatives**:  
- `print_ready` might require a component not listed in `available_outputs` (e.g., `raster_ready` or `screen_ready`).  
- The failure could stem from a missing resource (e.g., work units) or an unmet legal installation order.

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: foundational components required | provides: runtime, glyph, font readiness]
2. Confirm runtime_ready, glyph_ready, and font_ready in available_outputs before proceeding with higher-level component installations
3. Validate work unit consumption (3 units used for foundational sequence)
4. Check `available_outputs` for required dependencies (e.g., `layout_ready`, `text_ready`) before attempting to install `print_ready` or other components

## Constraints / Guardrails
- Must install foundational components (runtime → glyph → font) via the shared sequence
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 3 work units minimum for foundational sequence
- Higher-level dependencies must be validated after foundational sequence completion
