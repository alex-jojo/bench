---
name: dependency-cu05-cu05-r13
description: |
  Provisional Skill: Sequential Component Installation for Print Readiness with Base Component Reuse
---

### Provisional Skill: Sequential Component Installation for Print Readiness with Base Component Reuse

**Purpose**  
Installs core components via a reusable base sequence, then adds raster and print components to achieve print readiness.

**When to Use**  
When installing components for print readiness requiring runtime, glyph, font, text, raster, and print in sequence.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, text, raster, or print  
- `core-component-installation` must be available as a reusable skill  

**Workflow**  
1. [reuse skill: core-component-installation | when: runtime, glyph, font, text prerequisites | provides: text_ready]  
2. Install `raster` to enable image processing  
3. Install `print` to finalize print-ready output  

**Verification**  
Check that `text_ready` (from base skill) appears in `available_outputs` before proceeding, then confirm `raster_ready` and `print_ready` are added sequentially.

**Constraints / Guardrails**  
- Must follow base skill's exact order (runtime → glyph → font → text) through reuse  
- Cannot modify or skip steps in the base skill sequence  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `print_ready` as the final output, satisfying prerequisites for print workflows while reusing core component installation logic
