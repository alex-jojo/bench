---
name: dependency-cu05-cu05-r12
description: |
  Skill: Preview Installation Dependency with Core Component Reuse
---

### Skill: Preview Installation Dependency  
**Purpose**  
Installs `preview_ready` after ensuring all prerequisite components are installed via a reusable core sequence.

**When to Use**  
When installing `preview_ready` and the available outputs include `runtime_ready` from starting stock.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, or text  

**Workflow**  
1. [reuse skill: core-component-installation | when: preview installation | provides: runtime, glyph, font, text]  
2. Install `layout` to satisfy `preview_ready` prerequisite  
3. Install `preview` to produce `preview_ready`  

**Verification**  
Check that `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` appear in `available_outputs` sequentially before `preview_ready`.

**Constraints / Guardrails**  
- Must install components in exact order (core sequence → layout → preview)  
- Installing any component out of sequence voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `preview_ready` as the final output, satisfying prerequisites for preview workflows
