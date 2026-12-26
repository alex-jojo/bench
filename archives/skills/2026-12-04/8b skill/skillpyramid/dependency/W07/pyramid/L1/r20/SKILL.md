---
name: dependency-w07-r20
description: |
  Ensure delivery by verifying all required outputs are complete before submission
---

### Delivery Requires Complete Product Outputs  
**Purpose**  
Confirm all delivery acceptance rule outputs are available before attempting submission to avoid rejection.  

**When to Use**  
When finalizing a product delivery order that requires all specified outputs (e.g., `package_unit`, `assemble_unit`, `calibrate_bench`).  

**Inputs / Expected Context**  
- `available_outputs` containing all required deliverable outputs.  
- A valid delivery acceptance rule defining mandatory outputs.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: prerequisites confirmed | provides: tool output]  
2. Use `inspect` to verify all required outputs are present in `available_outputs`.  
3. If missing outputs exist (e.g., `package_unit`), complete remaining processing steps.  
4. Submit via `deliver` only after all acceptance rule outputs are confirmed.  

**Verification**  
Check `inspect` reports show all delivery acceptance rule outputs are in `available_outputs`.  

**Constraints / Guardrails**  
- Relies on `direct-tool-execution` for prerequisite validation.  
- Processing is single-use; incomplete outputs cause permanent failure.  

**Output**  
A validated product meeting all delivery acceptance rule requirements.
