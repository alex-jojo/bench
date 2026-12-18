---
name: dependency-cu05-cu05-r11
description: |
  Provisional Skill: Sequential Component Installation for Preview Readiness with Core Reuse
---

### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Purpose**  
Installs components in a sequence to achieve `preview_ready`, reusing core installation logic from `core-component-installation` for foundational dependencies.

**When to Use**  
When installing components for `preview_ready` that require runtime, glyph, font, and text as foundational prerequisites, followed by raster, screen, and preview.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, text, raster, screen, or preview  
- [reuse skill: core-component-installation | when: runtime_ready | provides: text_ready]

**Workflow**  
1. [reuse skill: core-component-installation | when: runtime_ready | provides: text_ready]  
2. Install `raster` to enable image processing capabilities  
3. Install `screen` to finalize display configuration  
4. Install `preview` to generate the final output  

**Verification**  
Check that `preview_ready` appears in `available_outputs` after all steps, confirming sequential dependency satisfaction.

**Constraints / Guardrails**  
- Must install components in exact order (runtime → glyph → font → text → raster → screen → preview)  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  
- Core installation steps must complete successfully before proceeding  

**Output**  
Provides `preview_ready` as the final output, satisfying prerequisites for preview workflows
