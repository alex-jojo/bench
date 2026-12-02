---
name: dependency-r12-r12
description: |
  Provisional Skill: Dictionary Attachment as a Prerequisite
---

### Provisional Skill: Dictionary Attachment as a Prerequisite  

**Supported Rule:**  
The `load_dictionary` tool must be executed **before** any operations that depend on the dictionary (e.g., `map_lines`, `index_accounts`), and its success hinges on the dictionary being available in the starting_stock or supplied via prior steps.  

**Applicability:**  
- **Required for:** Tasks requiring the dictionary (e.g., "Dictionary handoff" in this case).  
- **Order Dependency:** Must precede expansions (`expand_store`, `expand_period`) if those steps require dictionary-linked data.  
- **Failure Condition:** If the dictionary is absent from starting_stock or not supplied, `load_dictionary` will fail irreversibly, voiding the candidate.  

**Observations from Trajectory R12:**  
- The `load_dictionary` step failed with a `candidate_void` error, confirming that the dictionary was **not available** at the time of execution.  
- The starting_stock did not include the dictionary, and no prior tool (e.g., `index_accounts`) could have supplied it.  
- The failure invalidated the entire workflow, as the required output `dictionary_attached` was never achieved.  

**Unresolved Cases:**  
- **Alternative Explanation:** The dictionary might have been implicitly available via a missing tool (e.g., `index_accounts`), but the trajectory does not include such steps.  
- **Untested Possibility:** If the dictionary were supplied via a different tool (e.g., `map_lines`), could it be attached later? The evidence rules this out, as `load_dictionary` is explicitly required to attach the dictionary.  

**Conclusion:**  
The skill highlights that `load_dictionary` is critical but conditional on the dictionary's availability. Its failure in this case demonstrates that missing prerequisites can irreversibly block the workflow. Future tasks must verify the dictionary's presence before invoking this tool.
