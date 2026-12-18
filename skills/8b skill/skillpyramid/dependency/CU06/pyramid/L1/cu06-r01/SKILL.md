---
name: dependency-cu06-cu06-r01
description: |
  Installs `export_ready` by leveraging sequential dependency chain through shared atomic skill
---

### Sequential Export Installation

**Purpose**  
Installs `export_ready` by leveraging the shared sequential dependency chain through the atomic `sequential-component-installation` skill.

**When to Use**  
When `export_ready` requires prior installation of foundational components in a validated sequence.

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: export_required | provides: export_ready]  
2. Confirm `available_outputs` contains `export_ready` before submission  

**Verification**  
Check that `export_ready` is present in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Installing components with missing prerequisites voids the image.  
- Reuse ensures dependency chain integrity for `export_ready`.  

**Output**  
`export_ready` component installed via validated dependency sequence through shared atomic skill.
