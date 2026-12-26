---
name: dependency-w04-r16
description: |
  Skill: Packaging-Station Output Dependency with Core Preparation
---

### Skill: Packaging-Station Output Dependency with Core Preparation  
**Purpose**  
Ensure packaging-unit prerequisites are met by incorporating core preparation before proceeding to joint and assembly operations.

**When to Use**  
- When `package_unit` is the target output but its prerequisites remain undefined.  
- When workflows require core preparation as a prerequisite for joint and assembly steps.  

**Inputs / Expected Context**  
- Starting stock with raw core material (if not pre-treated).  
- No pre-existing `output:treat_core` or `output:form_core` unless explicitly provided.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: core preparation required | provides: treat_core and form_core]  
2. Execute `calibrate_bench` to produce `output:calibrate_bench`.  
3. Execute `tune_unit` to produce `output:tune_unit`.  
4. Execute `shape_joint` to produce `output:shape_joint`.  
5. Execute `assemble_unit` to produce `output:assemble_unit`.  
6. Attempt `package_unit` using all completed outputs.  

**Verification**  
- `inspect` confirms `output:form_core` (from core-preparation-sequence) and other required outputs are present.  
- `episode_completed_operations` lists all steps including core preparation and prior processing.  

**Constraints / Guardrails**  
- Core preparation is mandatory for workflows involving joint and assembly steps.  
- Cannot skip core preparation even if `treat_core`/`form_core` are present in starting stock.  
- Reusing this sequence avoids redundant processing in workflows requiring core preparation.  

**Output**  
- `output:package_unit` as the final product, contingent on all prerequisites being met.
