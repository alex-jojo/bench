---
name: dependency-cu07-cu07-r13
description: |
  Sequential Component Installation for Print Readiness with Reused Shared Sequence
---

### Sequential Component Installation for Print Readiness with Reused Shared Sequence

**Purpose**  
Installs components in a sequence that ensures Print readiness by reusing a validated shared sequence for prerequisite components.

**When to Use**  
Use this skill when installing components in the order: runtime → [glyph → font → text → layout → raster → pdf → export] (via shared sequence) → print to achieve Print readiness.

**Inputs / Expected Context**  
- `runtime_ready` must be present in the starting stock.  
- No other components are pre-installed.  

**Workflow**  
1. Install `runtime` to produce `runtime_ready`.  
2. [reuse skill: sequential-prerequisite-installation | when: glyph → font → text → layout → raster → pdf → export | provides: export_ready]  
3. Install `print` to produce `print_ready`.  

**Verification**  
- Confirm `runtime_ready` is present before starting.  
- Ensure `print_ready` is the final output after all steps are completed.  
- Verify that `export_ready` is produced through the shared sequence before installing `print`.  

**Constraints / Guardrails**  
- Each component must be installed exactly once and in the specified sequence.  
- Skipping any step or reordering components voids the image and ends the order.  
- The shared sequence must be used for glyph → font → text → layout → raster → pdf → export.  
- Ensure sufficient work units are available for all installation steps.  

**Output**  
- All components (runtime, glyph, font, text, layout, raster, pdf, export, print) are installed in sequence, leading to `print_ready` as the final output.
