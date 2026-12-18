---
name: dependency-cu07-cu07-r02
description: |
  Skill: Export Installation Prerequisites with Sequential Dependency Handling
---

### Skill: Export Installation Prerequisites  
**Purpose**  
Installs export-ready components by leveraging a validated sequence of prerequisite installations to ensure all dependencies are met before final output.

**When to Use**  
Use this skill when installing `export_ready` after ensuring all prerequisite components are installed in the required sequence (glyph → font → text → layout → raster → pdf).

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. [reuse skill: sequential-prerequisite-installation | when: "installing export-ready components" | provides: "validated prerequisite sequence"]  
2. Attempt `install_export` after confirming all prerequisites are installed.  

**Verification**  
- Confirm `export_ready` is produced after the full prerequisite sequence completes.  
- Ensure no missing dependencies were present during the sequence.  

**Constraints / Guardrails**  
- The prerequisite sequence must be completed before attempting `install_export`.  
- Skipping or reordering steps in the sequence voids the image.  
- Work units must cover all installation steps in the sequence.  

**Output**  
- `export_ready` produced after successful completion of the prerequisite sequence.
