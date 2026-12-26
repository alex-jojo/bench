---
name: dependency-w05-r12
description: |
  Provisional Skill: **Shape Joint Requires Activated Joint**
---

### Provisional Skill: **Shape Joint Requires Activated Joint**

**Supported Rules and Applicability**  
The trajectory demonstrates that the `shape_joint` tool failed due to a missing prerequisite. Observations establish that:  
- The `shape_joint` operation could not proceed after `form_core`, `calibrate_bench`, and `treat_core` were completed.  
- The starting stock included `treat_core` but not `activate_joint` (which was unprocessed).  
- The failure (`candidate_void`) indicates a dependency on an unmet input for `shape_joint`.  

**Distinguished Possibilities**  
- **Ruled Out**: The `shape_joint` does not require `form_core`, `calibrate_bench`, or `treat_core` as prerequisites, since these were present but did not resolve the failure.  
- **Untested**: The `shape_joint` may require additional steps (e.g., `assemble_unit`, `tune_unit`, or `activate_joint`), but the evidence confirms that `activate_joint` is critical.  

**Preserved Alternative Explanations**  
- The failure could stem from unobserved dependencies (e.g., calibration of tools not explicitly listed).  
- The `shape_joint` might require a sequence involving `activate_joint` and other tools not tested in this instance.  

**Conclusion**  
The trajectory confirms that `shape_joint` requires `activate_joint` as a prerequisite. This skill ensures the correct sequence: complete `activate_joint` before attempting `shape_joint`. Other steps (e.g., `form_core`, `calibrate_bench`) are insufficient alone.
