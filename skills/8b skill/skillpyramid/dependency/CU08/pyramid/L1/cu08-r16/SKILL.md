---
name: dependency-cu08-cu08-r16
description: |
  Installs raster-ready components via shared sequence
---

### Targeted Component Installation for Raster Output

**Purpose**  
Installs raster-ready components by reusing a shared sequence of core dependencies.

**When to Use**  
When the target output is `raster_ready`, requiring the full set of shared components.

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of the seven shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: installing core components | provides: runtime, glyph, font, text, layout, raster, pdf]  
2. Confirm `raster_ready` is in `available_outputs`  
3. Submit installation for `raster_ready`  

**Verification**  
Ensure `raster_ready` appears in `available_outputs` before submission.  

**Constraints / Guardrails**  
- Strict dependency order enforced by shared skill  
- No additional components installed beyond shared sequence  
- Missing prerequisites at any step causes irreversible failure  

**Output**  
`raster_ready` component ready for use in downstream tasks
