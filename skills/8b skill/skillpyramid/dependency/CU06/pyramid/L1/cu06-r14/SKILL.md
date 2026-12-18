---
name: dependency-cu06-cu06-r14
description: |
  Skill: Print Installation Prerequisite Dependency
---

### Skill: Print Installation Prerequisite Dependency  
**Purpose**  
Ensures Print installation requires a complete dependency chain up to Layout, leveraging a standardized sequential installation process.  

**When to Use**  
When installing Print and verifying that all prerequisite components (runtime → glyph → font → text → layout) are installed in sequence.  

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components from the sequential chain  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: dependency_chain_required | provides: layout_ready]  
2. [reuse skill: install_print | when: print_required | provides: print_ready]  

**Verification**  
Confirm `available_outputs` contains `layout_ready` before installing Print. Validate that the sequential chain completes successfully before proceeding.  

**Constraints / Guardrails**  
- Requires full dependency chain up to Layout (no shortcuts).  
- Work unit exhaustion during sequential installation will block Print installation.  
- Prerequisite failures during the chain void the image.  

**Output**  
Print-ready image with verified dependency chain up to Layout, ensuring installation success.
