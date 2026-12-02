---
name: dependency-w04-r14
description: |
  Assemble Unit Prerequisites with Core Preparation Reuse
---

### Provisional Skill: Assemble Unit Prerequisites  
**Purpose**  
Ensure all prerequisites for `assemble_unit` are met by reusing the core preparation sequence and additional required steps.

**When to Use**  
- When assembling units requires core preparation (`treat_core → form_core`) and calibration/tuning steps.  
- When the starting stock lacks pre-formed cores but contains raw materials.  

**Inputs / Expected Context**  
- Starting stock with raw core material (no prior processing).  
- No pre-existing `output:treat_core` or `output:form_core`.  
- Available `calibrate_bench`, `tune_unit`, and `activate_joint` outputs for final assembly.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: core prep needed | provides: treated and formed core]  
2. Execute `calibrate_bench` to produce `output:calibrate_bench`.  
3. Execute `tune_unit` to produce `output:tune_unit`.  
4. Execute `activate_joint` to produce `output:activate_joint`.  
5. Confirm all outputs (`form_core`, `calibrate_bench`, `tune_unit`, `activate_joint`) are available via `inspect` before invoking `assemble_unit`.  

**Verification**  
- `inspect` confirms `output:form_core` (from core-preparation-sequence) and other required outputs are present.  
- `episode_completed_operations` lists all prerequisite steps as completed.  

**Constraints / Guardrails**  
- Core preparation must complete successfully before proceeding to calibration/tuning.  
- Cannot skip steps in the core sequence or reorder operations.  
- Reusing `core-preparation-sequence` avoids redundant processing.  

**Output**  
- `output:assemble_unit` as the final product, requiring all prerequisite outputs to be available.
