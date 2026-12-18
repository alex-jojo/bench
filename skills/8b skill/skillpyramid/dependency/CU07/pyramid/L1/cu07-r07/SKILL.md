---
name: dependency-cu07-cu07-r07
description: |
  Installs runtime and reuses sequential prerequisite installation for layout readiness
---

### Provisional Skill: Layout Installation Sequence  
**Purpose**  
Installs the `runtime` component and reuses a shared prerequisite sequence to achieve `layout_ready`.

**When to Use**  
Use this skill when installing `layout` after `runtime` and requiring the shared prerequisite sequence for `layout`.

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. Install `runtime` to produce `runtime_ready`.  
2. [reuse skill: sequential-prerequisite-installation | when: runtime is installed | provides: installs glyph, font, text, layout, raster, pdf, export]  
3. Confirm `layout_ready` is achieved through the shared sequence.  

**Verification**  
- Confirm `runtime_ready` is installed before initiating the shared sequence.  
- Ensure `layout_ready` is the final output after all steps are completed.  

**Constraints / Guardrails**  
- `runtime` must be installed first; skipping it voids the image.  
- The shared sequence must be executed in full and in order.  
- Ensure sufficient work units are available for all installation steps.  

**Output**  
- `layout_ready` is achieved through the shared prerequisite sequence.
