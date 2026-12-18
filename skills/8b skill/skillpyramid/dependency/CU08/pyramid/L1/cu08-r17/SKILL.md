---
name: dependency-cu08-cu08-r17
description: |
  Installs screen component after shared core components
---

### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Purpose**  
Installs the screen component after ensuring all core components are properly installed through a reusable sequence.

**When to Use**  
When `screen_ready` is required and core components (runtime, glyph, font, text) are already installed via `sequential-component-installation`.

**Inputs / Expected Context**  
- `sequential-component-installation` must have successfully installed runtime, glyph, font, text  
- No pre-existing `screen_ready` component  
- Available work units for installation  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: installing core components | provides: runtime_ready, glyph_ready, font_ready, text_ready]  
2. Install `screen_ready` using `install_screen`  

**Verification**  
Confirm `screen_ready` is in `available_outputs` and all prerequisites (e.g., `text_ready`, `font_ready`) are met before submission.  

**Constraints / Guardrails**  
- Requires prior successful execution of `sequential-component-installation`  
- Strict installation order: skipping steps voids the image  
- Each component must be installed exactly once  
- Missing prerequisites at any step causes irreversible failure  

**Output**  
`screen_ready` ready for use in downstream tasks
