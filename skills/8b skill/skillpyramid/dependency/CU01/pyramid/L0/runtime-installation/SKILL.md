---
name: runtime-installation
description: |
  Installs the runtime component to provide foundational readiness for subsequent component installations
---

### Skill: Runtime Installation
**Purpose**  
Installs the `runtime` component to provide a foundational prerequisite for subsequent component installations.

**When to Use**  
- When installing any component that requires runtime readiness as a prerequisite.  
- Before installing components like `glyph`, `font`, `text`, `layout`, `preview`, `screen`, or `print`.  

**Inputs / Expected Context**  
- `starting_stock` may or may not include `runtime_ready` (supplier-locked, requires explicit installation).  
- No conflicting dependencies (e.g., `runtime_ready` must not already be in `available_outputs`).  

**Workflow**  
1. [reuse skill: runtime-installation | when: runtime readiness required | provides: runtime_ready]  
2. Execute `install_runtime` to produce `runtime_ready`.  
3. Verify `runtime_ready` is in `available_outputs` via `inspect`.  
4. Proceed to install subsequent components only after confirming `runtime_ready` is available.  

**Verification**  
- Confirm `runtime_ready` is listed in `available_outputs` after installation.  
- Ensure no irreversible failures (e.g., `candidate_void`) occur during installation.  

**Constraints / Guardrails**  
- **Single-use installation**: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- **Mandatory prerequisite**: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- **No resource constraints**: This step consumes 1 work unit.  

**Output**  
- `runtime_ready`: Confirmed availability in `available_outputs` after successful installation.
