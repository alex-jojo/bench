---
name: dependency-cu07-cu07-r09
description: |
  Provisional Skill: Sequential Component Installation for PDF Readiness with Shared Prerequisites
---

### Provisional Skill: Sequential Component Installation for PDF Readiness with Shared Prerequisites

**Purpose**  
Installs runtime components and reuses a shared sequence to achieve PDF readiness through prerequisite components.

**When to Use**  
Use this skill when installing `runtime` first, followed by the shared sequence of `glyph → font → text → layout → raster → pdf` to ensure all dependencies are satisfied before final output.

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. Install `runtime` to produce `runtime_ready`.  
2. [reuse skill: sequential-prerequisite-installation | when: "installing prerequisite components" | provides: "glyph, font, text, layout, raster, pdf, export"]  
3. Submit_installation  

**Verification**  
- Confirm that `runtime_ready` is installed first.  
- Ensure `pdf_ready` is the final output after the shared sequence completes.  

**Constraints / Guardrails**  
- The shared sequence must be used as-is; no modifications or reordering allowed.  
- Ensure sufficient work units are available for all installation steps.  
- Skipping the shared sequence or reordering components voids the image and ends the order.  

**Output**  
- `pdf_ready` is achieved through the shared sequence, with `runtime_ready` as the initial prerequisite.
