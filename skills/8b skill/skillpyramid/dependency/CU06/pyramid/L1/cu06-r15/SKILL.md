---
name: dependency-cu06-cu06-r15
description: |
  Installs components in a sequential dependency chain to achieve raster readiness
---

### Sequential Component Installation for Raster Readiness  
**Purpose**  
Installs foundational components in a predefined order to satisfy prerequisites for raster readiness.

**When to Use**  
When installing `raster` requiring foundational components to be installed in sequence.

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components  

**Workflow**  
[reuse skill: sequential-component-installation | when: dependency_chain_required | provides: raster_ready]  

**Verification**  
Confirm `available_outputs` contains `raster_ready` after the chain completes.

**Constraints / Guardrails**  
- Installing a component with missing prerequisites voids the image.  
- Reuse reference ensures dependency chain integrity.  

**Output**  
A fully installed dependency chain ending in `raster_ready` for target-specific workflows.
