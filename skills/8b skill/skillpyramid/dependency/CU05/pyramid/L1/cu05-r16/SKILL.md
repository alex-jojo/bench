---
name: dependency-cu05-cu05-r16
description: |
  Skill: Component Installation Order and Prerequisite Validation with Core Skill Reuse
---

### Skill: Component Installation Order and Prerequisite Validation  
**Purpose**  
Installs components in a sequence that builds on foundational elements while validating prerequisite dependencies for target outputs.

**When to Use**  
When installing components that require core foundations (runtime, glyph, font, text) followed by specialized components (layout, raster) and optional components (preview).

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, or text  
- `core-component-installation` must be available for reuse  

**Workflow**  
1. [reuse skill: core-component-installation | when: installing core components | provides: runtime, glyph, font, text]  
2. Install `layout` to enable structural organization  
3. Install `raster` to finalize visual rendering  

**Verification**  
Check that `text_ready` (from core skill), `layout_ready`, and `raster_ready` appear in `available_outputs` sequentially.

**Constraints / Guardrails**  
- Must use `core-component-installation` for core components first  
- Must install components in exact order (core → layout → raster)  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `raster_ready` as the final output, satisfying prerequisites for export, layout, preview, print, and screen workflows
