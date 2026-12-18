---
name: base-component-installation
description: |
  Delegates core component installation to a standardized sequence for prerequisite satisfaction
---

### Base Component Installation
**Purpose**  
Delegates essential component installation to a standardized sequence to ensure prerequisite satisfaction for downstream tasks.

**When to Use**  
When installing components that require runtime, glyph, font, and text as foundational prerequisites.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, or text  

**Workflow**  
[reuse skill: core-component-installation | when: runtime_ready and no prior glyph/font/text installs | provides: runtime → glyph → font → text sequence]

**Verification**  
Check that `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` appear in `available_outputs` sequentially.

**Constraints / Guardrails**  
- Must maintain exact installation order (runtime → glyph → font → text)  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `text_ready` as the final output, satisfying prerequisites for export, layout, preview, print, and screen workflows
