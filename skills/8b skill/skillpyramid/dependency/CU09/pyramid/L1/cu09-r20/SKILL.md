---
name: dependency-cu09-cu09-r20
description: |
  Provisional Skill: Text Installation Dependencies with Prerequisite Validation
---

### Provisional Skill: Text Installation Dependencies  
**Supported Rule:** To achieve `text_ready`, the components `font_ready` and `glyph_ready` must be installed first. This skill delegates prerequisite validation to a shared atomic skill to ensure dependency order and prevent irreversible failures.

**When to Use**  
When installing `text_ready` and `font_ready`/`glyph_ready` are required prerequisites.  

**Inputs / Expected Context**  
- `available_outputs`: List of currently installed components.  
- `required_prerequisites`: `font_ready` and `glyph_ready` must be explicitly defined.  

**Workflow**  
1. [reuse skill: validate-component-prerequisites | when: install text_ready | provides: validate font_ready and glyph_ready]  
2. If prerequisites are confirmed, install `text_ready` using `install_text`.  
3. If prerequisites are missing, void the image and end the order.  

**Verification**  
Confirm `font_ready` and `glyph_ready` are in `available_outputs` before `text_ready` installation. A failed validation triggers an immediate void.  

**Constraints / Guardrails**  
- Prerequisites must be explicitly defined as `font_ready` and `glyph_ready`.  
- Cannot validate implicit dependencies; only the listed prerequisites are checked.  
- Reusing this skill ensures consistency with shared validation logic.  

**Output**  
- `text_ready` if prerequisites are met.  
- Image voided if prerequisites are missing.
