---
name: dependency-cu08-cu08-r09
description: |
  Installs PDF-ready components by reusing a shared component installation sequence
---

### PDF-Ready Component Installation

**Purpose**  
Installs PDF-ready components by reusing a shared component installation sequence for foundational elements.

**When to Use**  
When requiring `pdf_ready` with no pre-installed components and needing the full dependency sequence.

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of the seven shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: install shared components | provides: runtime, glyph, font, text, layout, raster, pdf]  
2. Confirm `pdf_ready` is available in `available_outputs`  

**Verification**  
Validate `pdf_ready` exists in `available_outputs` before proceeding to higher-level installations. Submission is only valid when all shared components are installed.

**Constraints / Guardrails**  
- Strict dependency enforcement via reused skill  
- No direct installation steps allowed  
- Missing prerequisites at any step causes irreversible failure  

**Output**  
`pdf_ready` component ready for use in downstream tasks
