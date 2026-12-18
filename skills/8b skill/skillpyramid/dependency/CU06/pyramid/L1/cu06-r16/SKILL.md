---
name: dependency-cu06-cu06-r16
description: |
  Ensures raster_ready is installed before dependent components like print
---

### Dependency Raster Precedence

**Purpose**  
Guarantees raster_ready is installed before dependent components to prevent prerequisite failures.

**When to Use**  
When installing components (e.g., print) that require raster_ready as a prerequisite.

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: raster_required | provides: raster_ready]  
2. [reuse skill: install_print | when: print_required | provides: print_ready]  

**Verification**  
Confirm `available_outputs` contains `raster_ready` before attempting to install components that depend on it.

**Constraints / Guardrails**  
- Installing print without raster_ready voids the image.  
- Rely on the sequential installation pattern to ensure prerequisite availability.  

**Output**  
Raster_ready available for dependent components like print, ensuring installation sequence integrity.
