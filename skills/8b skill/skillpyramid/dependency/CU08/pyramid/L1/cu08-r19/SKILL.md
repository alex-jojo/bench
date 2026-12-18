---
name: dependency-cu08-cu08-r19
description: |
  Installs text readiness by reusing shared component sequence
---

### Provisional Skill: Sequential Component Installation for Text Readiness  
**Purpose**  
Installs text readiness by reusing the shared component installation sequence for foundational elements.

**When to Use**  
When text readiness is required and the shared component sequence is already available.

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- The shared component sequence must be available via reuse  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: core components needed | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, raster_ready, pdf_ready]  
2. Confirm all seven components are in `available_outputs` before proceeding  

**Verification**  
Check that `text_ready` and all prerequisite components (`runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `raster_ready`, `pdf_ready`) are present in `available_outputs`.  

**Constraints / Guardrails**  
- Strict order enforcement via shared skill  
- Each component must be installed exactly once  
- Missing prerequisites at any step causes irreversible failure  

**Output**  
Text readiness (`text_ready`) and all prerequisite components from the shared sequence, ready for downstream tasks
