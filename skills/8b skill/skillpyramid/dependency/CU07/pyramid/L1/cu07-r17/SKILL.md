---
name: dependency-cu07-cu07-r17
description: |
  Sequential Component Installation for Screen Readiness with Reused Prerequisites
---

### Sequential Component Installation for Screen Readiness  

**Purpose**  
Installs prerequisite components in a sequence to ensure all dependencies are met before finalizing screen readiness.

**When to Use**  
Use this skill when installing components in the order: runtime → [glyph → font → text → layout → raster → pdf → export] → screen to ensure all dependencies are satisfied before proceeding to the final output.

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. Install `runtime` to produce `runtime_ready`.  
2. [reuse skill: sequential-prerequisite-installation | when: runtime_ready is installed | provides: installs glyph, font, text, layout, raster, pdf, export in sequence]  
3. Install `screen` to produce `screen_ready`.  

**Verification**  
- Confirm that `runtime_ready` is installed first.  
- Ensure the shared prerequisite sequence (glyph → font → text → layout → raster → pdf → export) is completed before installing `screen`.  
- Validate that `screen_ready` is the final output after all steps are completed.  

**Constraints / Guardrails**  
- Each component must be installed exactly once and in the specified sequence.  
- Skipping any step or reordering components voids the image and ends the order.  
- Ensure sufficient work units are available for all installation steps.  

**Output**  
- All components (runtime, glyph, font, text, layout, raster, pdf, export, screen) are installed in sequence, leading to `screen_ready` as the final output.
