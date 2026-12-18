---
name: dependency-w09-r06
description: |
  Product-Vela Acceptance Workflow with Direct Tool Execution
---

### Product-Vela Acceptance Workflow with Direct Tool Execution  
**Purpose**  
Complete a product-vela acceptance workflow by directly executing required tools when prerequisites are confirmed, bypassing intermediate steps.  

**When to Use**  
- When the workpiece includes `output:activate_joint` as starting stock.  
- When the acceptance rule requires `output:shape_joint` and `output:calibrate_bench` without intermediate processing.  

**Inputs / Expected Context**  
- `available_outputs` confirms `output:activate_joint` is present.  
- Prerequisites for `shape_joint` and `calibrate_bench` are verified via inspection.  

**Workflow**  
1. **[reuse skill: direct-tool-execution | when: shape_joint prerequisites are met | provides: shape_joint output]**  
2. **[reuse skill: direct-tool-execution | when: calibrate_bench prerequisites are met | provides: calibrate_bench output]**  
3. **Submit** via `finish_work_order` for local acceptance.  

**Verification**  
- Confirm `output:shape_joint` and `output:calibrate_bench` are in `available_outputs` after execution.  
- Ensure no missing prerequisites, as verified by inspection reports.  

**Constraints / Guardrails**  
- **Prerequisite Verification**: Direct execution only allowed if prerequisites are explicitly confirmed via inspection.  
- **Tool-Specific**: Only `shape_joint` and `calibrate_bench` are supported through this workflow.  
- **No Redundancy**: Avoid executing without prerequisite checks, as it may fail with `missing_processing_prerequisite`.  

**Output**  
- Final product-vela acceptance via `finish_work_order` with required outputs `output:shape_joint` and `output:calibrate_bench`.
