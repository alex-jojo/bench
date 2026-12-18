---
name: dependency-cu06-cu06-r02
description: |
  Installs `export_ready` only after verifying the sequential dependency chain via a shared installation process
---

### Provisional Skill: Export Installation Prerequisites  
**Purpose**  
Installs `export_ready` only after confirming the complete sequential dependency chain required for its prerequisites.  

**When to Use**  
When installing `export_ready` and ensuring all foundational components (runtime, glyph, font, text, layout, pdf) are installed in the correct order.  

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: dependency_chain_required | provides: full_dependency_chain]  
2. [reuse skill: install_export | when: export_required | provides: export_ready]  

**Verification**  
Confirm `available_outputs` contains `export_ready` and all components in the dependency chain are installed in sequence.  

**Constraints / Guardrails**  
- Installing `export_ready` without completing the full dependency chain voids the image.  
- The shared sequential installation ensures prerequisite order and completeness.  

**Output**  
`export_ready` installed only after verifying the complete sequential dependency chain (runtime → glyph → font → text → layout → pdf → export).
