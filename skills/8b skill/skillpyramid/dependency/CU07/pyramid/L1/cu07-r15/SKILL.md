---
name: dependency-cu07-cu07-r15
description: |
  Installs the `raster` component after completing a prerequisite sequence
---

### Raster Installation with Prerequisite Sequence  
**Purpose**  
Installs the `raster` component after completing a prerequisite sequence to ensure dependency satisfaction.

**When to Use**  
Use this skill when `raster_ready` is required as the final output, with all prerequisite components installed in sequence.

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. [reuse skill: sequential-prerequisite-installation | when: glyph → font → text → layout → raster → pdf → export | provides: prerequisite sequence]  
2. Install `raster` to produce `raster_ready`.  

**Verification**  
- Confirm that the prerequisite sequence is completed before installing `raster`.  
- Ensure `raster_ready` is the final output after all steps are completed.  

**Constraints / Guardrails**  
- The prerequisite sequence must be completed in full before installing `raster`.  
- Skipping any step in the sequence voids the image and ends the order.  
- Ensure sufficient work units are available for all installation steps.  

**Output**  
- All prerequisite components are installed in sequence, leading to `raster_ready` as the final output.
