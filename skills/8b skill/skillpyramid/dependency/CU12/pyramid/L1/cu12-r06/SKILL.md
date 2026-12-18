---
name: dependency-cu12-cu12-r06
description: |
  Manages installation dependencies by reusing glyph installation with runtime validation
---

### Component Installation Dependency Management  
**Purpose**  
Manages installation dependencies by reusing the glyph installation process while enforcing prerequisite validation.  

**When to Use**  
When ensuring `glyph_ready` is installed as a foundational prerequisite for font, text, or layout workflows, while avoiding unnecessary component installations.  

**Inputs / Expected Context**  
- `runtime_ready` must be installed first (as inferred from dependency chains).  
- No other components are required for this standalone operation.  

**Workflow**  
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready | provides: glyph_ready]  
3. Verify `glyph_ready` is available before proceeding to higher-level installations.  
4. Avoid installing non-essential components (e.g., `install_font`, `install_print`) to prevent image invalidation.  

**Verification**  
Check `available_outputs` for `glyph_ready` after reuse. Confirm no invalidation occurred from extraneous installations.  

**Constraints / Guardrails**  
- Installing `glyph_ready` without `runtime_ready` voids the image.  
- This skill enforces strict adherence to required outputs and prohibits unverified installations.  
- Reuse of `install-glyph` is atomic and cannot be reordered with other installations.  

**Output**  
`glyph_ready` for use in font, text, or layout workflows, with dependency validation enforced.
