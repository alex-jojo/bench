---
name: dependency-cu05-cu05-r02
description: |
  Verifies dependencies for export installation using core component sequence
---

### Provisional Skill: Export Installation Dependency Verification  
**Purpose**  
Verifies prerequisite components are installed before attempting export_ready installation, using a standardized core sequence.

**When to Use**  
When installing `export_ready` requires confirmed availability of foundational components like `layout_ready`, `text_ready`, or `pdf_ready`.

**Inputs / Expected Context**  
- `core-component-installation` must have completed successfully  
- No prior installations of `layout`, `text`, or `pdf` components  

**Workflow**  
1. [reuse skill: core-component-installation | when: core dependencies | provides: runtime, glyph, font, text]  
2. Inspect `available_outputs` to confirm `layout_ready`, `text_ready`, or `pdf_ready` are present  
3. If dependencies satisfied, install `export_ready`  
4. Verify `export_ready` appears in `available_outputs`  

**Verification**  
Check that `export_ready` is available after successful core installation and dependency confirmation.

**Constraints / Guardrails**  
- Core sequence must complete before export installation  
- Missing dependencies after core installation voids the image  
- Each installation consumes 1 work unit  

**Output**  
Provides `export_ready` as the final output, dependent on verified core components
