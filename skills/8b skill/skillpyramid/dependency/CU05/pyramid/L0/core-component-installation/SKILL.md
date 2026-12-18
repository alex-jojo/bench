---
name: core-component-installation
description: |
  Installs essential components in sequence to satisfy dependencies for target outputs
---

### Core Component Installation
**Purpose**  
Installs essential components in a predefined order to ensure prerequisite satisfaction for downstream tasks.

**When to Use**  
When installing components that require runtime, glyph, font, and text as foundational prerequisites.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, or text  

**Workflow**  
[reuse skill: core-component-installation | when: runtime prerequisites | provides: runtime, glyph, font, text]  
1. Install `runtime` to establish base system compatibility  
2. Install `glyph` to provide foundational text rendering  
3. Install `font` to enable scalable text formatting  
4. Install `text` to complete core content processing  

**Verification**  
Check that `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` appear in `available_outputs` sequentially.

**Constraints / Guardrails**  
- Must install components in exact order (runtime → glyph → font → text)  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `text_ready` as the final output, satisfying prerequisites for export, layout, preview, print, and screen workflows
