---
name: dependency-cu08-cu08-r10
description: |
  Ensures PDF installation prerequisites via shared component sequence
---

### PDF Installation Prerequisites  
**Purpose**  
Verifies prerequisite components are installed before attempting `pdf_ready` installation, leveraging a shared component installation sequence.

**When to Use**  
Before installing `pdf_ready` when the shared component sequence must be validated as a prerequisite.

**Inputs / Expected Context**  
- Available work units for installation steps  
- No prior installation of the seven shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: "install core components" | provides: "runtime, glyph, font, text, layout, raster, pdf"]  

**Verification**  
Confirm all seven shared components are in `available_outputs` before proceeding. Submission is valid only when `pdf_ready` is installed.  

**Constraints / Guardrails**  
- Strict dependency on the shared sequence: skipping it voids the image  
- `pdf_ready` cannot be installed without the full sequence  
- Missing work units prevent installation steps  

**Output**  
`pdf_ready` installed with all prerequisite components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`) validated through the shared sequence
