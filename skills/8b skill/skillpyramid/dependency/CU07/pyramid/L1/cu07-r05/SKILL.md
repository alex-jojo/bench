---
name: dependency-cu07-cu07-r05
description: |
  Triggers sequential prerequisite installation workflow for glyph-first sequences
---

### Glyph Initialization in Sequential Workflow

**Purpose**  
Triggers the sequential prerequisite installation workflow starting with glyph installation.

**When to Use**  
Use this skill when initiating the sequence of prerequisite installations that culminate in `export_ready`.  

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
[reuse skill: sequential-prerequisite-installation | when: glyph installation initiated | provides: full prerequisite sequence]  
1. Initiate the sequential prerequisite installation process to ensure all dependencies are met.  
2. Await completion of the full sequence (glyph → font → text → layout → raster → pdf → export) to achieve `export_ready`.  

**Verification**  
- Confirm that the sequential-prerequisite-installation skill is invoked and completes successfully.  
- Ensure `export_ready` is the final output after all steps are completed.  

**Constraints / Guardrails**  
- This skill only initiates the sequence; it does not handle intermediate steps.  
- Skipping or altering the sequence voids the image and ends the order.  
- Ensure sufficient work units are available for all installation steps.  

**Output**  
- Full prerequisite sequence completed, resulting in `export_ready` as the final output.
