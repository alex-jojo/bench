---
name: dependency-cu11-cu11-r15
description: |
  Provisional Skill: Sequential Component Installation for Raster Readiness with Shared Foundation
---

### Provisional Skill: Sequential Component Installation for Raster Readiness with Shared Foundation  
**Supported Rules:**  
1. **Component Installation Order:** Installs foundational components via shared sequence, then adds task-specific components.  
2. **Resource Management:** Prioritizes work unit efficiency by leveraging the shared sequence's fixed cost.  
3. **Submission Timing:** Submits only after all required outputs (`raster_ready`) are achieved.  

**Unresolved Cases:**  
- **Alternative Sequences:** Not applicable, as the foundational sequence is now abstracted.  
- **Prerequisite Conflicts:** The shared sequence ensures no conflicts, as validated by its standalone implementation.  

**Observations:**  
- The shared sequence guarantees runtime_ready, glyph_ready, and font_ready.  
- Final submission confirms raster_ready and text_ready completion.  

## Purpose
Installs raster readiness by combining a shared foundational sequence with task-specific text processing.

## When to Use
- When requiring raster workflows with text processing
- When starting with empty starting_stock or needing to reset component state

## Inputs / Expected Context
- Available work units (minimum 3 units required for shared sequence + additional for text/raster)
- No pre-installed components in starting_stock
- Legal installation order constraints must be respected

## Workflow
1. [reuse skill: install-runtime-glyph-font-sequence | when: runtime/glyph/font required | provides: foundational sequence]
2. [install_text | when: text required | provides: text processing]
3. [install_raster | when: raster required | provides: raster readiness]

## Verification
- Confirm runtime_ready, glyph_ready, font_ready from reused skill
- Ensure text_ready and raster_ready in available_outputs
- Validate work unit consumption (3 units for sequence, additional for text/raster)

## Constraints / Guardrails
- Must follow shared sequence: runtime → glyph → font → text → raster
- Missing any component voids the image
- Each installation consumes 1 work unit
- Cannot install components out of sequence
- Requires minimum 3 work units for foundational sequence

## Output
Available_outputs containing runtime_ready, glyph_ready, font_ready, text_ready, and raster_ready
