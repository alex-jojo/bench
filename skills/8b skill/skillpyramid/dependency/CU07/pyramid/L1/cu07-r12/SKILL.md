---
name: dependency-cu07-cu07-r12
description: |
  Provisional Skill: Preview Installation Prerequisites with Runtime-Glyph Sequence
---

### Provisional Skill: Preview Installation Prerequisites with Runtime-Glyph Sequence  
**Purpose**  
Installs the `preview_ready` component after ensuring `runtime_ready` and `glyph_ready` are available through a reusable sequence.  

**When to Use**  
Use this sequence when installing `preview_ready` requires prior `runtime_ready` and `glyph_ready` installation, as observed in tasks involving preview dependencies.  

**Inputs / Expected Context**  
- `runtime-glyph-installation` must be completed to provide `runtime_ready` and `glyph_ready`.  
- No other components are required for this atomic sequence.  

**Workflow**  
1. [reuse skill: runtime-glyph-installation | when: installing preview prerequisites | provides: runtime and glyph]  
2. Install `preview_ready` using `install_preview` after confirming `runtime_ready` and `glyph_ready` are available.  

**Verification**  
- Confirm `runtime_ready` and `glyph_ready` are both present in `available_outputs` (via shared skill completion).  
- Ensure `preview_ready` is successfully installed without irreversible failures.  

**Constraints / Guardrails**  
- This sequence is critical for tasks requiring `preview_ready` dependencies.  
- Installing `preview_ready` without `runtime_ready` or `glyph_ready` voids the image (per observed failures).  
- Do not reorder steps; `runtime` and `glyph` must precede `preview`.  

**Output**  
Provides `preview_ready` for use in higher-level tasks after fulfilling runtime and glyph prerequisites.
