---
name: install-glyph
description: |
  Installs the Glyph component requiring runtime_ready as a prerequisite
---

### Install Glyph Component
**Purpose**  
Installs the locked Glyph component to produce `glyph_ready`, requiring `runtime_ready` as a prerequisite.

**When to Use**  
Use this skill when `runtime_ready` is available in `available_outputs` and `glyph_ready` is needed as a prerequisite for higher-level tasks.

**Inputs / Expected Context**  
- `runtime_ready` must be present in `available_outputs` before executing this skill.

**Workflow**  
1. Use `inspect` to confirm `runtime_ready` is available.  
2. Execute `[reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]` to install the Glyph component.  

**Verification**  
Check `available_outputs` for `glyph_ready` after installation to confirm success.

**Constraints / Guardrails**  
- Installing `glyph_ready` without `runtime_ready` permanently voids the image.  
- This skill is atomic and must be used exactly once in the correct sequence.  
- Cannot be reordered with other installations without violating prerequisite constraints.

**Output**  
`glyph_ready` for use in workflows requiring glyph-based rendering.
