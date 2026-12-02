---
name: core-preparation-sequence
description: |
  Sequential execution of core treatment and formation as a prerequisite for joint and assembly operations
---

### Core Preparation Sequence

**Purpose**  
Provide a reusable sequence for preparing the core through treatment and formation, required by multiple workflows involving joints and assemblies.

**When to Use**  
- When `treat_core` and `form_core` are prerequisites for subsequent steps like `activate_joint`, `shape_joint`, or `assemble_unit`.
- When the starting stock lacks pre-formed cores but contains raw materials.

**Inputs / Expected Context**  
- Starting stock with raw core material (no prior processing).
- No pre-existing `output:treat_core` or `output:form_core`.

**Workflow**  
1. Execute `treat_core` to produce `output:treat_core`.  
2. Execute `form_core` using the treated core to produce `output:form_core`.  
3. Confirm both outputs are available via `inspect` before proceeding to joint or assembly steps.

**Verification**  
- `inspect` confirms `output:treat_core` and `output:form_core` are present in `available_outputs`.  
- `episode_completed_operations` lists both `treat_core` and `form_core` as completed.

**Constraints / Guardrails**  
- Cannot be interrupted or reordered; both steps are required.  
- Reusing this sequence avoids redundant processing in workflows requiring core preparation.  
- Does not include optional steps like calibration or tuning.

**Output**  
- `output:form_core` as the final product of the sequence, ready for use in joint activation, shaping, or assembly.
