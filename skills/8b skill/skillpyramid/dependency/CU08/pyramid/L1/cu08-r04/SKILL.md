---
name: dependency-cu08-cu08-r04
description: |
  Manages font installation dependencies by reusing core component installation
---

### Font Installation Dependency Management

**Purpose**  
Ensures font installation (`font_ready`) occurs only after all prerequisite components are installed, using a shared sequence of core components.

**When to Use**  
Before installing font-specific components when the shared core components (`runtime_ready`, `glyph_ready`, etc.) must be pre-installed.

**Inputs / Expected Context**  
- `available_outputs` containing prerequisites like `runtime_ready` and `glyph_ready`  
- Work units available for installation steps  
- No pre-installed `font_ready` or dependent components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: core components required | provides: runtime, glyph, font, text, layout, raster, pdf]  
2. Verify `font_ready` is in `available_outputs` before proceeding to font-specific tasks  

**Verification**  
Confirm `font_ready` appears in `available_outputs` after the shared sequence completes. Proceed only if all prerequisites are satisfied.

**Constraints / Guardrails**  
- Strict dependency: Missing shared components voids the image  
- Cannot install `font_ready` without completing the full core sequence  
- Reuse reference must be used exactly as specified  

**Output**  
`font_ready` available for use in downstream tasks, with all prerequisite components installed via shared sequence
