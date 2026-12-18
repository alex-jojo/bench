---
name: dependency-w06-r12
description: |
  Produce shaped joint via direct tool execution when core preparation is complete
---

### Provisional Skill: Shaped Joint Production Dependency  
**Purpose**  
Generate a shaped joint output using direct tool execution when core preparation prerequisites are satisfied.

**When to Use**  
- When `form_core` and `treat_core` are present in starting_stock.  
- When `shape_joint` execution fails due to unobserved dependencies.  

**Inputs / Expected Context**  
- `form_core` and `treat_core` must be available in starting_stock.  
- No prior tool execution required for `shape_joint`.  

**Workflow**  
1. Verify `form_core` and `treat_core` are available via starting_stock.  
2. [reuse skill: direct-tool-execution | when: prerequisites confirmed | provides: tool output]  
3. If `shape_joint` fails, investigate unobserved dependencies (e.g., `calibrate_bench` or `activate_joint`).  
4. Proceed with assembly or tuning if prerequisites are resolved.  

**Verification**  
- Confirm `output:shape_joint` is available after successful tool execution.  
- Check for `missing_processing_prerequisite` errors to identify unmet dependencies.  

**Constraints / Guardrails**  
- Only valid when `form_core` and `treat_core` are explicitly present in starting_stock.  
- Single-use: Repeating tool execution after failure scraps the workpiece.  
- Cannot bypass unobserved dependencies without additional validation.  

**Output**  
- `output:shape_joint` if prerequisites are satisfied; otherwise, dependency gap alert.
