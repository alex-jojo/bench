---
name: dependency-w07-r19
description: |
  Execute core/joint preparation and calibration using direct tool execution for all intermediate steps, ensuring prerequisite validation before each operation.
---

### Provisional Skill: Core and Joint Preparation Followed by Assembly and Calibration

**Purpose**  
Execute core/joint preparation and calibration using direct tool execution for all intermediate steps, ensuring prerequisite validation before each operation.

**When to Use**  
When preparing components for product-nova, requiring sequential core treatment, core forming, joint activation, joint shaping, assembly, and calibration.

**Inputs / Expected Context**  
- Starting stock with core and joint materials  
- Available tools: treat_core, form_core, activate_joint, shape_joint, assemble_unit, calibrate_bench  
- Prerequisite outputs must be validated via `inspect` before execution  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: core treatment prerequisites are met | provides: treat_core]  
2. [reuse skill: direct-tool-execution | when: core forming prerequisites are met | provides: form_core]  
3. [reuse skill: direct-tool-execution | when: joint activation prerequisites are met | provides: activate_joint]  
4. [reuse skill: direct-tool-execution | when: joint shaping prerequisites are met | provides: shape_joint]  
5. [reuse skill: direct-tool-execution | when: assembly prerequisites are met | provides: assemble_unit]  
6. [reuse skill: direct-tool-execution | when: calibration prerequisites are met | provides: calibrate_bench]  
7. Verify all required outputs are available via `inspect`.  
8. Attempt submission with `finish_work_order` if acceptance criteria are met.  

**Verification**  
Check that all intermediate outputs (`treat_core`, `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`) appear in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Processing is single-use; repeating a completed operation scraps the workpiece.  
- Requires explicit confirmation that prerequisites are met (e.g., via `inspect`) for each tool execution.  

**Output**  
Intermediate components: `treat_core`, `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench` for product-nova preparation.
