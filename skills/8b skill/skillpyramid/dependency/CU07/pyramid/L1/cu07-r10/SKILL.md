---
name: dependency-cu07-cu07-r10
description: |
  Installs PDF prerequisites by reusing a shared sequence of component installations
---

### Provisional Skill: PDF Installation Prerequisites  
**Purpose**  
Installs PDF prerequisites by reusing a shared sequence of component installations to ensure all dependencies are met before attempting PDF installation.

**When to Use**  
Use this skill when installing PDF components that require prerequisite components in the sequence: glyph → font → text → layout → raster → pdf → export.

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. [reuse skill: sequential-prerequisite-installation | when: installing pdf prerequisites | provides: sequential component installation]  
   - Delegates to the shared sequence to install all required components in order.  

**Verification**  
- Confirm that `export_ready` is the final output after the sequence completes.  
- Ensure no missing prerequisites were present during the sequence.  

**Constraints / Guardrails**  
- The sequence must be executed in full; skipping steps voids the image.  
- This skill does not handle PDF installation itself—only prerequisite setup.  

**Output**  
- `export_ready` as the final output after completing the prerequisite sequence.
