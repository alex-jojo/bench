---
name: dependency-cu05-cu05-r20
description: |
  Installs text components with prerequisite dependencies using a shared sequence
---

### Text Component Installation

**Purpose**  
Installs text-related components in sequence to satisfy dependencies for target outputs, leveraging a shared installation workflow.

**When to Use**  
When installing `text_ready` as the sole output, with `glyph_ready` and `font_ready` available or installable.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, or text  

**Workflow**  
1. [reuse core-component-installation when: runtime_ready is available | provides: glyph_ready, font_ready, text_ready]  
2. Install `screen_ready` if required (optional, dependent on external prerequisites)  

**Verification**  
Check that `glyph_ready`, `font_ready`, and `text_ready` appear in `available_outputs` sequentially. Confirm `screen_ready` installation only if prerequisites are met.

**Constraints / Guardrails**  
- Must install components in exact order (runtime → glyph → font → text)  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `text_ready` as the final output, satisfying prerequisites for export, layout, preview, print, and screen workflows
