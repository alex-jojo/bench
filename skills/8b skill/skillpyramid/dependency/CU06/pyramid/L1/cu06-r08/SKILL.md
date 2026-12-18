---
name: dependency-cu06-cu06-r08
description: |
  Provisional Skill: **Preview Installation Prerequisites with Sequential Chain**
---

### Provisional Skill: **Preview Installation Prerequisites with Sequential Chain**

**Purpose**  
Verifies prerequisite dependencies for `preview_ready` by ensuring the full sequential component installation chain is completed before attempting installation.

**When to Use**  
When installing `preview_ready` and confirming all foundational components (runtime → glyph → font → text → layout → pdf) are installed in sequence to satisfy dependencies.

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components from the dependency chain  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: chain_required | provides: full_dependency_chain]  
2. [reuse skill: install_preview | when: preview_required | provides: preview_ready]  

**Verification**  
Confirm `available_outputs` contains `preview_ready` only after the full dependency chain (runtime → ... → pdf) is successfully installed.  

**Constraints / Guardrails**  
- Installing `preview_ready` without completing the full dependency chain voids the image.  
- The sequential-component-installation skill must execute fully before attempting `preview_ready`.  
- Reuse references ensure dependency chain integrity and prevent irreversible failures.  

**Output**  
A validated dependency chain (runtime → glyph → font → text → layout → pdf) with `preview_ready` installed successfully, satisfying all prerequisites.
