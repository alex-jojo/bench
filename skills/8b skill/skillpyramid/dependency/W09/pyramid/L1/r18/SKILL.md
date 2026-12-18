---
name: dependency-w09-r18
description: |
  Core and Joint Preparation for Product-Luma using direct tool execution
---

### Core and Joint Preparation for Product-Luma  
**Purpose**  
Prepare core and joint components by executing required tools directly when prerequisites are confirmed, ensuring readiness for subsequent assembly or delivery.  

**When to Use**  
- When core treatment, joint activation, or calibration are required as standalone steps in a workflow.  
- When prerequisites for tools like `treat_core`, `shape_joint`, or `calibrate_bench` are already verified via inspection.  

**Inputs / Expected Context**  
- Confirmed `available_outputs` via `inspect` showing prerequisites for `treat_core`, `shape_joint`, or `calibrate_bench`.  
- Explicit requirement for core/joint outputs in the work order (e.g., `output:treat_core`, `output:shape_joint`).  

**Workflow**  
1. **Inspect** the workpiece to verify prerequisites for core/joint tools.  
2. **Execute direct tool operations** using the `direct-tool-execution` skill for:  
   - [reuse skill: direct-tool-execution | when: treat_core is needed | provides: treated core]  
   - [reuse skill: direct-tool-execution | when: shape_joint is needed | provides: shaped joint]  
   - [reuse skill: direct-tool-execution | when: calibrate_bench is needed | provides: calibrated fixture]  
3. **Re-inspect** to confirm all target outputs are available.  
4. **Proceed to assembly** or submit via `finish_work_order` if all requirements are met.  

**Verification**  
- Confirm `output:treat_core`, `output:shape_joint`, and `output:calibrate_bench` are in `available_outputs`.  
- Ensure no missing prerequisites, as validated by `inspect` reports.  

**Constraints / Guardrails**  
- **Prerequisite Validation**: Requires confirmed `available_outputs` before executing `direct-tool-execution`.  
- **Tool-Specific**: Only applies to `treat_core`, `shape_joint`, and `calibrate_bench` as defined in the shared pattern.  
- **No Redundancy**: Avoid reuse if prerequisites are unverified to prevent `missing_processing_prerequisite` errors.  

**Output**  
- `output:treat_core` (treated core)  
- `output:shape_joint` (shaped joint)  
- `output:calibrate_bench` (calibrated fixture)
