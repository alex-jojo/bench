---
name: dependency-cu06-cu06-r12
description: |
  Verifies prerequisite dependencies for preview installation using sequential component chain
---

### Dependency Verification for Preview Installation  
**Purpose**  
Ensures all required components are installed in the correct order before attempting to install `preview_ready`.

**When to Use**  
When installing `preview_ready` and needing to verify that all prerequisite components (e.g., `layout_ready`, `text_ready`) are available through the sequential dependency chain.

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components from the dependency chain  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: preview_required | provides: dependency_chain]  
2. Confirm `available_outputs` includes `layout_ready` (and other required components) from the chain  
3. [reuse skill: install_preview | when: preview_required | provides: preview_ready]  

**Verification**  
Check that `available_outputs` contains `layout_ready` and other prerequisites before proceeding to install `preview_ready`.

**Constraints / Guardrails**  
- Requires successful completion of the sequential component chain up to `layout_ready`  
- Installing `preview_ready` with missing prerequisites from the chain voids the image  
- Reuse reference ensures dependency chain integrity  

**Output**  
`preview_ready` installed only after confirming all prerequisite components are available from the sequential dependency chain
