---
name: dependency-cu05-cu05-r17
description: |
  Installs screen_ready component with sequential dependencies using base component installation
---

### Provisional Skill: Sequential Component Installation for Screen Readiness

**Purpose**  
Installs the `screen_ready` component after completing core prerequisite components using a reusable base installation sequence.

**When to Use**  
When installing `screen_ready` requires runtime, glyph, font, text, and raster components in sequence.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, text, or raster  

**Workflow**  
1. [reuse skill: core-component-installation | when: screen readiness | provides: core components]  
2. Install `raster` to complete the sequence for screen readiness  
3. Install `screen_ready` to meet the target output  

**Verification**  
Check that `screen_ready` appears in `available_outputs` after all prerequisite components (runtime, glyph, font, text, raster) are installed.

**Constraints / Guardrails**  
- Must install components in exact order: base components → raster → screen_ready  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  
- Core components (runtime, glyph, font, text) must be installed via the reused skill  

**Output**  
Provides `screen_ready` as the final output, satisfying prerequisites for screen-related workflows
