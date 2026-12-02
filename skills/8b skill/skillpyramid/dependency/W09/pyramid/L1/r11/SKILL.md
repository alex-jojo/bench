---
name: dependency-w09-r11
description: |
  Provisional Skill: Form Core Requires Treated Core as a Prerequisite
---

### Provisional Skill: Form Core Requires Treated Core as a Prerequisite

#### **Established Observations**  
The trajectory demonstrates that the `form_core` operation failed due to a **missing processing prerequisite** (terminal cause: `missing_processing_prerequisite`). The starting stock included the `activated_joint` output but not `treat_core`. The sequence of steps included:  
1. `shape_joint` (produced `shape_joint`).  
2. `calibrate_bench` (produced `calibrate_bench`).  
3. `form_core` (failed).  

The failure suggests that `form_core` requires an input not yet processed. While the tool’s description does not explicitly list prerequisites, the evidence rules out the possibility that `form_core` can proceed without `treat_core`, as its absence directly correlates with the failure.  

#### **Unresolved Cases**  
- **Untested Possibility**: `form_core` may require `treat_core` as an input. This is supported by the failure when `treat_core` was unprocessed but cannot be confirmed definitively without further experimentation.  
- **Alternative Explanations**: The failure could also stem from unobserved dependencies (e.g., `assemble_unit` or `tune_unit` outputs) or incorrect sequencing of operations. However, the observed failure aligns most strongly with the absence of `treat_core`.  

#### **Applicability**  
This skill applies to workflows requiring `form_core` as a deliverable. It highlights the necessity of verifying prerequisite outputs (e.g., `treat_core`) before attempting `form_core`, even if the tool’s documentation does not explicitly state dependencies.  

#### **Note**  
A single failure does not confirm an "always" rule. Further testing with `treat_core` processed before `form_core` would validate this hypothesis.

## Workflow
1. [reuse skill: treat-core-operation | when: treat_core is missing | provides: treat_core]  
2. `shape_joint` (produces `shape_joint`).  
3. `calibrate_bench` (produces `calibrate_bench`).  
4. `form_core` (requires `treat_core` as prerequisite).
