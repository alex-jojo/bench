---
name: validate-component-prerequisites
description: |
  Ensures prerequisite components are installed before proceeding with a new installation, preventing irreversible failures.
---

### Validate Component Prerequisites

**Purpose**  
Confirms prerequisite components are available in `available_outputs` before attempting installation, avoiding voided images and failed operations.

**When to Use**  
Before installing any component that depends on other components (e.g., `install_glyph`, `install_font`, `install_layout`).  

**Inputs / Expected Context**  
- `available_outputs`: List of currently installed components.  
- `required_prerequisites`: Explicitly defined dependencies for the target component (e.g., `runtime_ready` for `glyph_ready`).  

**Workflow**  
1. [reuse skill: validate-component-prerequisites | when: prerequisite validation required | provides: prerequisite checks]  
2. Use `inspect` to read `available_outputs` and confirm all required prerequisites are present.  
3. If prerequisites are met, proceed with the installation.  
4. If prerequisites are missing, void the image and end the order to prevent irreversible failures.  

**Verification**  
Check that `available_outputs` includes all required prerequisites before installation. A failed inspection triggers an immediate void.  

**Constraints / Guardrails**  
- Must be called before any installation with dependencies.  
- Cannot validate implicit or unlisted dependencies; prerequisites must be explicitly defined.  
- Reusing this skill ensures consistency across all installation workflows.  

**Output**  
- Confirms prerequisite availability or voids the image if dependencies are missing.
