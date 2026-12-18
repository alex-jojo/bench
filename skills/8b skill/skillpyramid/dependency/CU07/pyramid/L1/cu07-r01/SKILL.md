---
name: dependency-cu07-cu07-r01
description: |
  Sequential Component Installation for Export Readiness using shared prerequisite workflow
---

### Sequential Component Installation for Export Readiness  
**Purpose**  
Installs components in a fixed sequence to ensure all dependencies are satisfied before producing `export_ready`.

**When to Use**  
Use this skill when installing components in the sequence: glyph → font → text → layout → raster → pdf → export to ensure all dependencies are satisfied before proceeding to the final output. Requires `runtime_ready` in the starting stock.

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. [reuse skill: sequential-prerequisite-installation | when: runtime_ready | provides: glyph → font → text → layout → raster → pdf → export sequence]  
2. Confirm `export_ready` is produced as the final output after all steps are completed.

**Verification**  
- Confirm that `export_ready` is the final output after the shared sequence completes.  
- Ensure no components were skipped or reordered, as this would void the image.

**Constraints / Guardrails**  
- The shared sequence must be used exactly as specified; alterations void the image.  
- Ensure sufficient work units are available for the installation steps.  
- This skill is specific to workflows requiring `export_ready`; other outputs like `print_ready` or `preview_ready` require different sequences.

**Output**  
- `export_ready` as the final output after installing all prerequisite components in sequence.
