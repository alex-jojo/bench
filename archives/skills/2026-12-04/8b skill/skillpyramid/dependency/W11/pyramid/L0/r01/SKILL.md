---
name: dependency-w11-r01
description: |
  Skill: Direct Treated Core Production
---

### Skill: Direct Treated Core Production  
**Supported Rules**:  
- If the work order's target is `output:treat_core` and no prior processing steps are required (as indicated by `starting_stock` and inspection), directly use the `treat_core` tool to produce the required output.  
- Submission via `finish_work_order` is valid once `output:treat_core` is available, as it meets the acceptance rule for the target.  

**Applicability**:  
- **Valid**: In this case, `treat_core` was executed without prerequisites (no `form_core` or `calibrate_bench` steps), and the output was accepted.  
- **Unresolved**: If the target required additional outputs (e.g., `form_core` as an input for `treat_core`), this approach would fail. The evidence does not rule out such dependencies in other scenarios.  

**Untested Possibility**:  
- A work order requiring `output:treat_core` might implicitly depend on prior steps (e.g., calibration or core formation). This trajectory does not address such cases.  

**Evidence Rules Out**:  
- Repeated use of `treat_core` after completion would scrap the workpiece (per "Processing is single-use").  
- No other tools (e.g., `shape_joint`, `assemble_unit`) were needed for this specific target.  

**Alternative Explanations**:  
- The `treat_core` tool might require hidden prerequisites not observed here (e.g., resource constraints or unlisted inputs).  
- The `finish_work_order` submission could fail if the target required additional outputs (e.g., packaging or tuning).  

This skill is provisional and applies only to cases matching the observed conditions.
