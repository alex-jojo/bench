---
name: dependency-cu05-cu05-r06
description: |
  Validates component installation prerequisites while delegating sequential installation to core skill
---

### Prerequisite Validation for Component Installation  
**Purpose**  
Validates component installation prerequisites while delegating sequential installation to a core skill to ensure dependency satisfaction.

**When to Use**  
When installing components that require runtime, glyph, font, and text as foundational prerequisites, with optional components like preview or print.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, or text  
- Optional components (preview, print) may be requested but are not mandatory  

**Workflow**  
1. [reuse skill: core-component-installation | when: runtime, glyph, font, text required | provides: sequential installation]  
2. Verify `text_ready` is available in `available_outputs`  
3. If `preview_ready` or `print_ready` are requested:  
   - Check for prerequisite availability (e.g., `layout_ready` for preview)  
   - Only install if prerequisites are met  
   - Avoid installing unnecessary components to prevent candidate voiding  

**Verification**  
Confirm `text_ready` appears in `available_outputs` after core installation. Check for prerequisite availability before installing optional components.

**Constraints / Guardrails**  
- Must install components in sequence via core skill (runtime → glyph → font → text)  
- Installing optional components without prerequisites voids the image  
- Each core installation step consumes 1 work unit  
- Cannot install components outside core skill's defined sequence  

**Output**  
Provides `text_ready` as foundational output, with optional `preview_ready`/`print_ready` if prerequisites are met, ensuring dependency satisfaction without image voiding
