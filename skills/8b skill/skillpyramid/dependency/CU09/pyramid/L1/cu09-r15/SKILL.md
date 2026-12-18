---
name: dependency-cu09-cu09-r15
description: |
  Sequential Component Installation for Raster Readiness with Prerequisite Validation
---

### Sequential Component Installation for Raster Readiness with Prerequisite Validation  
**Purpose**  
Installs components in a dependency-ordered sequence to achieve `raster_ready`, ensuring prerequisites are validated before each installation step to prevent irreversible failures.

**When to Use**  
When delivering `raster_ready` through a sequential installation of `runtime`, `glyph`, `font`, `layout`, `pdf`, and `raster` components.

**Inputs / Expected Context**  
- `available_outputs`: List of currently installed components.  
- `required_prerequisites`: Defined dependencies for each component (e.g., `runtime_ready` for `glyph_ready`).  

**Workflow**  
1. [reuse skill: validate-component-prerequisites | when: before installing runtime | provides: confirm runtime prerequisites]  
2. install_runtime  
3. [reuse skill: validate-component-prerequisites | when: before installing glyph | provides: confirm glyph prerequisites]  
4. install_glyph  
5. [reuse skill: validate-component-prerequisites | when: before installing font | provides: confirm font prerequisites]  
6. install_font  
7. [reuse skill: validate-component-prerequisites | when: before installing layout | provides: confirm layout prerequisites]  
8. install_layout  
9. [reuse skill: validate-component-prerequisites | when: before installing pdf | provides: confirm pdf prerequisites]  
10. install_pdf  
11. [reuse skill: validate-component-prerequisites | when: before installing raster | provides: confirm raster prerequisites]  
12. install_raster  
13. submit_installation  

**Verification**  
Check that `available_outputs` includes all required prerequisites before each installation. A failed validation triggers an immediate void.  

**Constraints / Guardrails**  
- Must validate prerequisites before installing components with dependencies.  
- Cannot omit validation steps; ensures consistency across all installation workflows.  
- Reusing this skill preserves flexibility for alternative sequences while enforcing prerequisite checks.  

**Output**  
- `raster_ready` installed sequentially with validated prerequisites.  
- Submission confirmed when all required outputs are fulfilled.
