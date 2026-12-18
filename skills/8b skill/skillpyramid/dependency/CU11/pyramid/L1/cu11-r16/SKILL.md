---
name: dependency-cu11-cu11-r16
description: |
  Provisional Skill: Sequential Component Installation with Prerequisite Checks
---

### Provisional Skill: Sequential Component Installation with Prerequisite Checks  
**Supported Rules:**  
1. **Order Dependency:** Install components in a sequence that satisfies prerequisites. For example, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `raster_ready` were installed incrementally, suggesting dependencies (e.g., `text_ready` may be required for `layout_ready`).  
2. **Prerequisite Validation:** Before installing a component, ensure all its dependencies are present. The failure to install `preview_ready` (due to "missing_processing_prerequisite") indicates an untested possibility: `preview_ready` may require an unstated component (e.g., `screen_ready` or `print_ready`) or a specific order not observed in this case.  
3. **Resource Management:** Track work units and calls. Installing `raster_ready` consumed 5 work units (from 11 to 6), leaving sufficient units for subsequent steps.  

**Observations:**  
- The successful installation of `raster_ready` (step 5) confirms that prior components (`font_ready`, `glyph_ready`, `layout_ready`, `text_ready`, and `runtime_ready`) were valid prerequisites.  
- The failed `preview_ready` installation (step 6) rules out `raster_ready` as the missing prerequisite but leaves unresolved whether `preview_ready` requires an unstated dependency (e.g., `screen_ready` or `print_ready`).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains unidentified. While the trajectory shows `preview_ready` was attempted after `raster_ready`, the failure suggests an unmet dependency not listed in the starting stock or earlier steps.  
- The sequence of installing non-target components (e.g., `font`, `glyph`, `text`, `layout`) may reflect hidden dependencies for the final target (`raster_ready`) or unrelated legal installations.  

**Applicability:**  
This skill applies to work orders requiring multiple component installations with explicit prerequisites. It does not establish a universal rule for all components but highlights the need to validate dependencies before installation.

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: runtime → glyph → font foundation required | provides: sequential prerequisite installation]
2. [reuse skill: install_raster | when: raster_ready required | provides: raster component installation]
3. [reuse skill: install_preview | when: preview_ready required | provides: preview component installation]

## Constraints / Guardrails
- Must install foundational sequence via [reuse skill: install-runtime-glyph-font-sequence] (runtime → glyph → font)
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires 3 work units minimum for foundational sequence
- Preview installation may fail due to unstated dependencies
