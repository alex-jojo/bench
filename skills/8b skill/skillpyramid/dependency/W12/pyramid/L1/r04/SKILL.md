---
name: dependency-w12-r04
description: |
  Produce shape_joint output by reusing direct-tool-execution when activate_joint is in starting stock
---

### Direct Shaping from Activated Joint  
**Purpose**  
Produce `output:shape_joint` by reusing the `direct-tool-execution` skill when `output:activate_joint` is present in starting stock.  

**When to Use**  
- When `output:activate_joint` is confirmed in starting_stock.  
- For local orders targeting `output:shape_joint` without intermediate dependencies.  

**Inputs / Expected Context**  
- `output:activate_joint` must be present in starting_stock.  
- No prerequisites like calibration or assembly are required.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: output:activate_joint is available | provides: shape_joint output]  
2. Inspect to confirm `output:shape_joint` is produced.  
3. Submit using `finish_work_order` for local acceptance.  

**Verification**  
- Confirm `output:shape_joint` appears in available_outputs.  
- Ensure no intermediate steps (e.g., calibration) were executed.  

**Constraints / Guardrails**  
- Only valid when `output:activate_joint` is pre-existing.  
- Cannot be used for tools requiring hidden prerequisites (e.g., `assemble_unit` before `tune_unit`).  

**Output**  
- `output:shape_joint` produced via shared direct-tool-execution from starting_stock.
