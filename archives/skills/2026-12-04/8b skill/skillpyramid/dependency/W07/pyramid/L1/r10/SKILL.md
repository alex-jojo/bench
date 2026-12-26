---
name: dependency-w07-r10
description: |
  Sequential Processing for Product Delivery with Direct Tool Execution
---

### Sequential Processing for Product Delivery with Direct Tool Execution  
**Purpose**  
Achieve product delivery through a validated sequence of tool executions and calibrations, reusing direct tool execution for prerequisite-satisfied operations.  

**When to Use**  
For workflows requiring core preparation, unit assembly, tuning, calibration, and packaging before delivery.  

**Inputs / Expected Context**  
- Starting stock provides `shape_joint` and `activate_joint`.  
- All prerequisites for `treat_core`, `form_core`, `assemble_unit`, `tune_unit`, `calibrate_bench`, and `package_unit` must be met via `inspect`.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: `treat_core` prerequisites are met | provides: `output:treat_core`]  
2. [reuse skill: direct-tool-execution | when: `form_core` prerequisites are met | provides: `output:form_core`]  
3. [reuse skill: direct-tool-execution | when: `assemble_unit` prerequisites are met | provides: `output:assemble_unit`]  
4. [reuse skill: direct-tool-execution | when: `tune_unit` prerequisites are met | provides: `output:tune_unit`]  
5. [reuse skill: direct-tool-execution | when: `calibrate_bench` prerequisites are met | provides: `output:calibrate_bench`]  
6. [reuse skill: direct-tool-execution | when: `package_unit` prerequisites are met | provides: `output:package_unit`]  
7. Submit via `deliver` after confirming all outputs are in `available_outputs`.  

**Verification**  
Check `available_outputs` contains `treat_core`, `form_core`, `assemble_unit`, `tune_unit`, `calibrate_bench`, and `package_unit` before submission.  

**Constraints / Guardrails**  
- Prerequisites must be explicitly confirmed via `inspect` before reuse.  
- Skipping `treat_core`/`form_core` invalidates the core; `shape_joint`/`activate_joint` cannot be reprocessed.  
- `calibrate_bench` and `tune_unit` are mandatory for delivery compliance.  

**Output**  
A fully packaged product ready for delivery via `deliver`.
