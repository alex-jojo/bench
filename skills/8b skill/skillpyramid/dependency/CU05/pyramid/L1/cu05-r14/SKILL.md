---
name: dependency-cu05-cu05-r14
description: |
  Skill: Print Installation Dependency Management with Core Component Reuse
---

### Skill: Print Installation Dependency Management  
**Purpose**  
Manages dependencies for `print_ready` by reusing a standardized core component installation sequence to ensure prerequisite satisfaction.

**When to Use**  
When installing `print_ready` and requiring foundational components like `runtime`, `glyph`, `font`, and `text` to be installed first.

**Inputs / Expected Context**  
- `runtime_ready` must be available from starting stock  
- No prior installations of glyph, font, or text  
- `raster_ready` must be available for downstream tasks  

**Workflow**  
1. [reuse skill: core-component-installation | when: installing core components | provides: runtime, glyph, font, text]  
2. Install `raster_ready` to enable advanced rendering capabilities  
3. Validate all prerequisites for `print_ready` (e.g., `layout_ready`, `screen_ready`)  
4. Install `print_ready` only after confirming all dependencies are satisfied  

**Verification**  
Check that `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` appear in `available_outputs` sequentially. Confirm `print_ready` is installed only after all dependencies are validated.

**Constraints / Guardrails**  
- Must install base components via the referenced skill to maintain sequence integrity  
- Installing `print_ready` without proper prerequisites voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `print_ready` as the final output, satisfying prerequisites for downstream workflows while reusing standardized core components.
