---
name: dependency-r09-r19
description: |
  Provisional Skill: Dictionary Attachment Protocol
---

### Provisional Skill: Dictionary Attachment Protocol

**Established Rule**:  
To achieve the `dictionary_attached` output required for the "Dictionary handoff" task, the `load_dictionary` tool **must be invoked explicitly**. Observations from trajectory R19 confirm that the publication failed despite completing `expand_account` and inspecting the worksheet, as the required `dictionary_attached` output was never generated. The `load_dictionary` tool is the **only mechanism** in the interface that produces this output.

**Applicability**:  
This rule applies when the target deliverable explicitly requires `dictionary_attached` and the starting_stock does not already include it. In R19, the starting_stock contained `base_worksheet`, `period_expanded`, and `store_expanded`, but not `dictionary_attached`, necessitating the use of `load_dictionary`.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Using `expand_account`, `inspect`, or other tools to indirectly generate `dictionary_attached` (as seen in R19, where these steps failed to produce the required output).  
- **Untested**: Whether `load_dictionary` requires prior expansion of account groups (e.g., `expand_account`) as a prerequisite. While `expand_account` was used in R19, it did not enable `load_dictionary` to succeed, suggesting independence, but this remains unconfirmed.

**Alternative Explanations Preserved**:  
The failure in R19 could theoretically stem from missing prerequisites for `load_dictionary` (e.g., an unexpanded account group or missing batch metadata). However, the evidence does not confirm this, and the tool’s description does not specify such dependencies. Thus, the skill focuses on the confirmed necessity of `load_dictionary` rather than speculative prerequisites.
