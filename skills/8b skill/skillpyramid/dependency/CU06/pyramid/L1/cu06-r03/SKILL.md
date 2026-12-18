---
name: dependency-cu06-cu06-r03
description: |
  Installs font-ready components via sequential dependency chain
---

### Provisional Skill: Sequential Font Installation via Dependency Chain  
**Purpose**  
Installs font-ready components by leveraging a predefined sequential dependency chain to ensure prerequisites are met.  

**When to Use**  
When installing `font_ready` as the final output, requiring foundational components to be installed in a specific order.  

**Inputs / Expected Context**  
- `starting_stock` contains `runtime_ready`  
- `available_outputs` includes previously installed components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: font_required | provides: font_ready]  
2. Confirm `font_ready` is present in `available_outputs` before proceeding.  

**Verification**  
Check that `available_outputs` contains `font_ready` to confirm successful installation.  

**Constraints / Guardrails**  
- Installing a component with missing prerequisites voids the image.  
- The dependency chain must be completed in sequence.  
- Reuse reference ensures dependency chain integrity.  

**Output**  
A fully installed `font_ready` component with prerequisite dependencies (runtime → glyph → font) satisfied.
