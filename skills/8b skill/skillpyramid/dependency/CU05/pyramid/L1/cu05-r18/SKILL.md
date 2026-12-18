---
name: dependency-cu05-cu05-r18
description: |
  Installs `screen_ready` component after foundational dependencies via core workflow
---

### Provisional Skill: Screen Installation Prerequisite Dependency  
**Purpose**  
Installs `screen_ready` component after ensuring foundational dependencies through a standardized core workflow.

**When to Use**  
When installing `screen_ready` requires prior installation of runtime, glyph, font, and text components via a verified core sequence.

**Inputs / Expected Context**  
- `core-component-installation` must be completed to provide `text_ready`  
- No prior installations of runtime, glyph, font, or text  

**Workflow**  
1. [reuse skill: core-component-installation | when: foundational dependencies | provides: text_ready]  
2. Install `screen` to complete display system configuration  

**Verification**  
Check that `text_ready` appears in `available_outputs` from core workflow, then confirm `screen_ready` is available after installation.

**Constraints / Guardrails**  
- Must execute core workflow first (runtime → glyph → font → text)  
- Installing `screen` without completed core workflow voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `screen_ready` as the final output, satisfying prerequisites for display workflows
