---
name: dependency-cu07-cu07-r18
description: |
  Skill: Screen Installation Prerequisites with Runtime-Glyph Sequence
---

### Skill: Screen Installation Prerequisites with Runtime-Glyph Sequence  
**Purpose**  
Installs `screen_ready` only after ensuring all dependencies, including the critical `runtime_ready` → `glyph_ready` sequence, are met.  

**When to Use**  
Use this sequence when installing `screen_ready` requires both the runtime-glyph dependency chain and additional components like `layout_ready` or `text_ready`.  

**Inputs / Expected Context**  
- `runtime_ready` must be present in `starting_stock` or previously installed.  
- No other components are required for the runtime-glyph sequence.  
- Additional dependencies like `layout_ready` or `text_ready` may be missing.  

**Workflow**  
1. [reuse skill: runtime-glyph-installation | when: screen_ready dependency | provides: runtime_ready, glyph_ready]  
2. Inspect `available_outputs` to confirm `runtime_ready` and `glyph_ready` are present.  
3. Verify if `layout_ready` or `text_ready` (or other required components) are available.  
4. If missing, install prerequisite components before attempting `install_screen`.  
5. Proceed to install `screen_ready` only after all dependencies are satisfied.  

**Verification**  
- Confirm `runtime_ready`, `glyph_ready`, and all required dependencies are in `available_outputs`.  
- Ensure no irreversible failures occurred during installation.  

**Constraints / Guardrails**  
- The runtime-glyph sequence is mandatory for screen installation.  
- Missing dependencies like `layout_ready` or `text_ready` will void the image.  
- Do not skip the runtime-glyph sequence even if `runtime_ready` is already present.  

**Output**  
Provides `screen_ready` after validating all dependencies, including the runtime-glyph sequence.
