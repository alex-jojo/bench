---
name: dependency-w04-r13
description: |
  Shaped Joint Production with Core Preparation Dependency
---

### Provisional Skill: Shaped Joint Production with Core Preparation Dependency  

**Purpose**  
Produce `output:shape_joint` after completing core preparation steps, ensuring all prerequisites are met for joint shaping.  

**When to Use**  
- When `shape_joint` requires prior core preparation (treat_core → form_core).  
- When starting stock lacks pre-formed cores but contains raw materials.  

**Inputs / Expected Context**  
- Starting stock with raw core material (no prior processing).  
- No pre-existing `output:treat_core` or `output:form_core`.  
- Core preparation sequence must be completed before attempting `shape_joint`.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: core preparation required | provides: treated and formed core]  
2. Execute `shape_joint` using the formed core.  
3. Confirm `output:shape_joint` is available via `inspect` before proceeding.  

**Verification**  
- `inspect` confirms `output:form_core` from the core-preparation-sequence and `output:shape_joint` are present in `available_outputs`.  
- `episode_completed_operations` lists both `core-preparation-sequence` and `shape_joint` as completed.  

**Constraints / Guardrails**  
- Core preparation is mandatory; skipping it causes `missing_processing_prerequisite` for `shape_joint`.  
- Cannot reorder steps; core preparation must precede joint shaping.  
- Does not include calibration or tuning steps.  

**Output**  
- `output:shape_joint` as the final product of the joint-shaping process.
