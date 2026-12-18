---
name: dependency-cu05-cu05-r15
description: |
  Skill: Sequential Component Installation for Target Output with Base Components
---

### Skill: Sequential Component Installation for Target Output with Base Components  
**Purpose**  
Leverages core component installation to satisfy dependencies for target outputs through a reusable sequence.

**When to Use**  
When installing components requiring runtime, glyph, font, and text as foundational prerequisites before proceeding to target outputs like raster_ready.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, or text  

**Workflow**  
1. [reuse skill: core-component-installation | when: runtime_ready | provides: core components]  
2. Install `raster` to achieve the target output (`raster_ready`)  

**Verification**  
Check that `text_ready` (from base installation) and `raster_ready` appear in `available_outputs` sequentially.

**Constraints / Guardrails**  
- Must use core-component-installation in exact order (runtime → glyph → font → text)  
- Installing any component outside this sequence voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `raster_ready` as the final output, satisfying prerequisites for export, layout, preview, print, and screen workflows
