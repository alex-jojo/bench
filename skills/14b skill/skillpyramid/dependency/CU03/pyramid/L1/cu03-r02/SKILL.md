---
name: dependency-cu03-cu03-r02
description: |
  Export Installation Dependency Analysis with shared prerequisite management
---

### Provisional Skill: Export Installation Dependency Analysis

**Observed Conditions:**
- Installing `export_ready` failed with a "missing_processing_prerequisite" error after successfully installing `font_ready` and `glyph_ready`.
- The initial state included `runtime_ready` from `starting_stock`.
- The failure occurred despite installing `font` and `glyph`, indicating these components alone are insufficient for `export`.

**Supported Rules:**
1. **Prerequisite Dependency:** `export_ready` requires at least one additional untested component or installation order beyond `font` and `glyph`.
2. **Irreversible Failure:** Installing a component with missing prerequisites voids the image and ends the order (as seen in step 4).

**Unresolved Cases:**
- **Untested Possibility:** The missing prerequisite could be another component (e.g., `layout`, `raster`, or `print`) not installed in this trajectory, or a specific installation sequence (e.g., `font` must precede `glyph`).
- **Alternative Explanations:** The `runtime_ready` might require further configuration, or `export` might depend on a combination of components not tested here.

**Applicability:**
- Always check for unmet prerequisites before installing `export`. Reuse the shared prerequisite management system to handle dependency validation. Avoid assuming component sufficiency based on partial success.

## Workflow
1. Inspect available_outputs and completed operations to identify missing prerequisites
2. [reuse skill: prerequisite-dependency-management | when: dependency validation needed | provides: sequential prerequisite installation]
3. Verify `export_ready` is available in available_outputs after dependency resolution
4. Submit only when all required outputs are confirmed in available_outputs

## Verification
Confirm no image voiding occurred and `export_ready` is present without unmet dependencies

## Constraints / Guardrails
- Never install components that are already present in starting_stock
- Avoid speculative installations of unrelated components
- Submit immediately when required_output is achieved

## Output
Valid work image with `export_ready` confirmed and no unmet dependencies
