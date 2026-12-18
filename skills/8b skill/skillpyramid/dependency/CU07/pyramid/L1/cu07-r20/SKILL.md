---
name: dependency-cu07-cu07-r20
description: |
  Skill: Text Installation Dependency Chain with Shared Prerequisite Sequence
---

### Skill: Text Installation Dependency Chain  
**Purpose**  
Installs text-related components using a shared prerequisite sequence to ensure dependency satisfaction before achieving the target output.

**When to Use**  
Use this skill when installing components that require the sequence: glyph → font → text → layout → raster → pdf → export to ensure all dependencies are satisfied before proceeding to the final output.

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. [reuse skill: sequential-prerequisite-installation | when: glyph → font → text → layout → raster → pdf → export | provides: sequential prerequisite installation]  
2. Confirm `text_ready` is available as part of the completed sequence.  

**Verification**  
- Confirm that the shared prerequisite sequence is executed in full.  
- Ensure `text_ready` is available as the intermediate output after the sequence completes.  

**Constraints / Guardrails**  
- The shared sequence must be executed in full and cannot be skipped or reordered.  
- Ensure sufficient work units are available for all installation steps.  
- Installing unrelated components (e.g., `print_ready`) after the sequence completes may introduce conflicts.  

**Output**  
- `text_ready` is available as the intermediate output after the shared prerequisite sequence completes.
