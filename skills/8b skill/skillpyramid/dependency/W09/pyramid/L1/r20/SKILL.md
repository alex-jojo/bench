---
name: dependency-w09-r20
description: |
  Ensure delivery acceptance by completing all required processing steps, including packaging, before submission.
---

### Provisional Skill: **Delivery Requires Full Processing Chain Including Packaging**

**Purpose**  
Ensure delivery acceptance by completing all required processing steps, including packaging, before submission.

**When to Use**  
- When delivering a product that requires the full processing chain (form_core, assemble_unit, calibrate_bench, tune_unit, package_unit).  
- When prerequisites for all outputs are confirmed via inspection.  

**Inputs / Expected Context**  
- A confirmed `available_outputs` state via `inspect` that includes all prerequisites for the target tools.  
- The workpiece must have all required outputs defined in the product's acceptance rule.  

**Workflow**  
1. **Inspect** the workpiece to verify all prerequisites for required tools (e.g., `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`).  
2. [reuse skill: direct-tool-execution | when: prerequisites confirmed | provides: direct tool execution]  
3. **Re-inspect** to confirm all target outputs (`form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available.  
4. **Submit** via `deliver` for product delivery.  

**Verification**  
- Confirm all outputs in the product's acceptance rule are in `available_outputs` after execution.  
- Ensure no prerequisites are missing, as indicated by inspection reports.  

**Constraints / Guardrails**  
- **Mandatory Steps**: `package_unit` must be executed to satisfy delivery acceptance rules.  
- **Tool-Specific**: Direct execution of tools (e.g., `package_unit`) must follow prerequisite confirmation.  
- **No Redundancy**: Avoid executing this skill if prerequisites are unverified, as it may fail with `missing_processing_prerequisite`.  

**Output**  
- A fully processed product with all required outputs (`form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) available for delivery.
