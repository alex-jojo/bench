---
name: dependency-cu05-cu05-r07
description: |
  Skill: Sequential Component Installation for Layout Readiness with Base Components
---

### Skill: Sequential Component Installation for Layout Readiness with Base Components  
**Purpose**  
Installs layout-ready components after foundational base components via reuse.

**When to Use**  
When installing `layout_ready` after core components like `runtime`, `glyph`, `font`, and `text`.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, or text  

**Workflow**  
1. [reuse skill: core-component-installation | when: runtime, glyph, font, text prerequisites | provides: core components]  
2. Install `layout` to complete layout readiness  

**Verification**  
Check that `text_ready` (from core components) and `layout_ready` appear in `available_outputs` sequentially.

**Constraints / Guardrails**  
- Must follow core-component-installation's exact order (runtime → glyph → font → text)  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `layout_ready` as the final output, satisfying prerequisites for export, layout, preview, print, and screen workflows
