---
name: dependency-w04-r15
description: |
  Tuning-Station Output Prerequisites with Core Preparation
---

### Provisional Skill: Tuning-Station Output Prerequisites

**Purpose**  
Provide a reusable sequence for preparing the core through treatment and formation, required by multiple workflows involving joints and assemblies, while maintaining tuning-specific prerequisites.

**When to Use**  
- When `tune_unit` requires `output:tune_unit` with prerequisites including core preparation and calibration.  
- When starting stock lacks pre-formed cores but contains raw materials.  

**Inputs / Expected Context**  
- Starting stock with raw core material (no prior processing).  
- No pre-existing `output:treat_core` or `output:form_core`.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: form_core is needed | provides: treated and formed core]  
2. Execute `activate_joint` to produce `output:activate_joint`.  
3. Execute `shape_joint` using the activated joint to produce `output:shape_joint`.  
4. Execute `assemble_unit` with the shaped joint to produce `output:assemble_unit`.  
5. Execute `calibrate_bench` to produce `output:calibrate_bench`.  

**Verification**  
- `inspect` confirms `output:form_core` (from core-preparation-sequence) and all subsequent outputs are present in `available_outputs`.  
- `episode_completed_operations` lists `core-preparation-sequence`, `activate_joint`, `shape_joint`, `assemble_unit`, and `calibrate_bench` as completed.  

**Constraints / Guardrails**  
- Cannot be reordered; all steps must complete sequentially.  
- Reusing `core-preparation-sequence` avoids redundant core processing.  
- Does not include optional steps like inspection or packaging.  

**Output**  
- `output:tune_unit` as the final product of the sequence, ready for delivery.
