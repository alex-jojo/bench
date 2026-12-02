---
name: dependency-cu01-cu01-r05
description: |
  Ensures runtime installation before glyph component deployment
---

### Provisional Skill: **Runtime Installation as a Prerequisite for Glyph Installation**

**Purpose**  
Guarantees runtime initialization is completed before glyph component installation through delegated execution of the canonical runtime installation skill.

**When to Use**  
- When glyph installation is required as a target output  
- In workflows where runtime initialization must precede glyph component deployment  

**Inputs / Expected Context**  
- `starting_stock` must not contain `runtime_ready`  
- No pre-existing `runtime_ready` in `available_outputs`  
- Access to the canonical `runtime-installation` skill  

**Workflow**  
1. [reuse skill: runtime-installation | when: install_runtime | provides: runtime_ready]  
2. Verify `runtime_ready` is in `available_outputs` via `inspect`  
3. Proceed with `install_glyph` after confirming runtime readiness  

**Verification**  
- Confirm `runtime_ready` appears in `available_outputs` post-installation  
- Validate `glyph_ready` installation succeeds only after runtime prerequisite is met  

**Constraints / Guardrails**  
- Single-use installation: Reinstalling runtime after `runtime_ready` voids the image  
- Mandatory prerequisite: Failure to complete runtime installation before glyph deployment results in voided candidates  
- No resource constraints: This step consumes 1 work unit for runtime installation  

**Output**  
- `glyph_ready`: Confirmed availability in `available_outputs` after successful runtime-dependent installation
