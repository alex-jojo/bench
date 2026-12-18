---
name: dependency-cu12-cu12-r02
description: |
  Skill: Export Installation Prerequisite Verification with Glyph Dependency
---

### Skill: Export Installation Prerequisite Verification  
**Purpose**  
Verifies prerequisites for installing `export_ready`, including glyph installation as a foundational requirement.  

**When to Use**  
Before attempting `install_export` when `runtime_ready` and `glyph_ready` are required but not yet installed.  

**Inputs / Expected Context**  
- `runtime_ready` must be installed first (as inferred from dependency chains).  
- `glyph_ready` must be installed as a prerequisite for Export workflows.  

**Workflow**  
1. Use `inspect` to confirm `runtime_ready` is available.  
2. [reuse skill: install-glyph | when: runtime_ready is confirmed | provides: glyph_ready]  
3. Execute `install_export` to produce `export_ready`.  

**Verification**  
Check `available_outputs` for `glyph_ready` and `export_ready` after installation.  

**Constraints / Guardrails**  
- Installing `export_ready` without `glyph_ready` or `runtime_ready` voids the image.  
- This skill is atomic and cannot be reordered with other installations.  

**Output**  
`export_ready` for use in export workflows, with `glyph_ready` as a verified prerequisite.
