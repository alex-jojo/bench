---
name: dependency-cu06-cu06-r18
description: |
  Ensures prerequisite components are installed in sequence before target-component installation
---

### Provisional Skill: Component Installation Prerequisites and Task Completion

**Purpose**  
Ensures prerequisite components are installed in the correct sequence before attempting to install target components, using a standardized dependency chain.

**When to Use**  
When verifying installation prerequisites or installing components that depend on sequential foundational components (e.g., `screen_ready` requiring `runtime_ready` through `layout_ready`).

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components from the dependency chain  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: dependency_chain_required | provides: complete_dependency_chain]  
2. Confirm `available_outputs` includes all components in the sequence: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `export_ready` → `preview_ready` → `print_ready` → `raster_ready` → `screen_ready`  

**Verification**  
Validate that the dependency chain is fully installed and `available_outputs` contains all components in the correct order before proceeding to target-specific installations.

**Constraints / Guardrails**  
- Installing a component with missing prerequisites voids the image.  
- The dependency chain must be completed before attempting to install target components.  
- Reuse of `sequential-component-installation` ensures consistent prerequisite handling.  

**Output**  
A verified dependency chain (runtime → glyph → font → text → layout → pdf → export → preview → print → raster → screen) ready for target-component installation.
