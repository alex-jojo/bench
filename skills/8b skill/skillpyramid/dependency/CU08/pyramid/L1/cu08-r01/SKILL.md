---
name: dependency-cu08-cu08-r01
description: |
  Installs export-ready components using shared core dependencies
---

### Sequential Export Component Installation

**Purpose**  
Installs `export_ready` after ensuring all foundational components are in place via a shared dependency chain.

**When to Use**  
When `export_ready` is the target output and the shared core components (runtime, glyph, font, text, layout, raster, pdf) are not already installed.

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of the seven shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: installing core components | provides: runtime, glyph, font, text, layout, raster, pdf]  
2. Install `export_ready` using `install_export`  

**Verification**  
Confirm `export_ready` is in `available_outputs` and all shared components are present before submission. Submission is only valid when all prerequisites are met.  

**Constraints / Guardrails**  
- Strict order enforced by the shared skill's workflow  
- Missing prerequisites at any step causes irreversible failure  
- Cannot install `export_ready` without completing the shared dependency chain  

**Output**  
`export_ready` component ready for use, with all foundational components installed via the shared skill
