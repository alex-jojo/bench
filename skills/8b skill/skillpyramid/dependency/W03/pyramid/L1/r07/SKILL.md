---
name: dependency-w03-r07
description: |
  Provisional Skill: Direct Tuning with Pre-Calibrated Fixture
---

### Provisional Skill: Direct Tuning with Pre-Calibrated Fixture  
**Purpose**  
Execute the `tune_unit` tool directly to produce `output:tune_unit` when a pre-calibrated fixture is available.  

**When to Use**  
When the starting stock explicitly includes the calibrated fixture (`output:calibrate_bench`), allowing immediate tool application without intermediate steps.  

**Inputs / Expected Context**  
- `output:calibrate_bench` must be present in starting stock  
- No additional prerequisites required  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: calibrated fixture present | provides: tune_unit output]  
2. Verify `output:tune_unit` availability via inspection  

**Verification**  
Confirm `output:tune_unit` appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires pre-existing `output:calibrate_bench` in starting stock  
- No intermediate processing steps allowed  
- Only valid when calibrated fixture is explicitly present  

**Output**  
`output:tune_unit` generated through direct tool execution
