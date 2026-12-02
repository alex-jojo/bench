---
name: dependency-r07-r06
description: |
  Reporting-Line Assignment Workflow with Group Expansion Prerequisites
---

### Provisional Skill: Reporting-Line Assignment Workflow  
**Supported Rules:**  
1. **Dictionary Attachment First:** `load_dictionary` must precede `[reuse skill: group-expansion-indexing-prerequisites | when: expand groups and index accounts | provides: expanded groups and account index]` to establish the account mapping framework.  
2. **Group Expansion and Indexing:** The reused skill produces expanded groups and account index, which are prerequisites for `map_lines`.  
3. **Final Publication:** Once `mapped_rows` is generated, `publish` must be used immediately to submit the deliverable, as delaying publication voids the candidate.  

**Applicability:**  
This sequence applies to work orders requiring `mapped_rows` as the deliverable, where the starting_stock includes `source_rows` and exposed groups (`account_expanded`, `period_expanded`, `store_expanded`). The workflow assumes the supplier has already provided the base worksheet and batch.  

**Unresolved Cases:**  
- **Alternative Orderings:** While `load_dictionary` and the reused skill are critical, the evidence does not rule out scenarios where intermediate inspections (`inspect`) might reorder steps. However, this trajectory validates the direct sequence as optimal.  
- **Resource Constraints:** If work units are insufficient (e.g., <4), publication cannot occur, but this is a general limitation, not a rule specific to this task.  

**Cited Evidence:**  
Trajectory R06 demonstrates success with 4 calls (`load_dictionary` → `[reuse skill: group-expansion-indexing-prerequisites | when: expand groups and index accounts | provides: expanded groups and account index]` → `map_lines` → `publish`), achieving a process score of 1.0. This rules out missing steps (e.g., `expand_*` tools) for this deliverable, as they are now encapsulated in the shared prerequisite skill.  

**Note:** This skill is provisional and applies only to the specific conditions of the recorded trajectory. Other workflows may exist under different constraints.
