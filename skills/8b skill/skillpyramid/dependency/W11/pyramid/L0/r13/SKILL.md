---
name: dependency-w11-r13
description: |
  Provisional Skill: Assembly-Station Output Dependency
---

### Provisional Skill: Assembly-Station Output Dependency  
**Supported Rules:**  
- **Required Inputs for `assemble_unit`:** The `assemble_unit` tool requires the `form_core` output (treated core) and the `activate_joint` output (already present in starting stock).  
- **Processing Order:** `form_core` must precede `treat_core`, which must precede `assemble_unit`.  
- **Acceptance Condition:** A product or delivery order requires all outputs in its acceptance rule (e.g., `output:assemble_unit`).  

**Observations:**  
- The trajectory failed at `assemble_unit` due to a **missing prerequisite** (`form_core` not produced).  
- `treat_core` was executed before `form_core`, which may violate dependency rules (if `treat_core` requires `form_core` as input).  
- The starting stock included `activate_joint` but not `form_core`, and no prior steps produced it.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `assemble_unit` require additional outputs (e.g., `calibrate_bench` or `tune_unit`)? The evidence does not confirm or rule this out.  
- **Alternative Explanation:** The failure might stem from insufficient work units or reordered operations, but the terminal cause explicitly cites a **missing processing prerequisite**.  

**Applicability:**  
This skill applies to work orders requiring `output:assemble_unit`, emphasizing the necessity of `form_core` as a foundational step. Reordering `form_core` before `treat_core` and `assemble_unit` could resolve the dependency issue.
