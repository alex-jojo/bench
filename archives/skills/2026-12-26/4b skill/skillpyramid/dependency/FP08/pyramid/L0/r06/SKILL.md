---
name: dependency-fp08-r06
description: |
  **Provisional Skill: \"Wall Openings Not Cut Due to Missing Processing Step\"**
---

**Provisional Skill: "Wall Openings Not Cut Due to Missing Processing Step"**  

**Established Conditions:**  
- The trajectory executed steps to stitch sheets, calibrate the mosaic, extract wall axes, split intersections, and weld endpoints, but **never invoked `cut_openings`**, the only tool that produces `walls_with_openings`.  
- The `trace_rooms` step failed with a `candidate_void`, indicating a missing prerequisite for that operation.  
- The required output `walls_with_openings` was not generated, despite the availability of intermediate artifacts like `wall_network` and `split_axes`.  

**Tested vs. Untested Possibilities:**  
- **Rules Out:** The required output `walls_with_openings` could not be achieved through alternative tools (e.g., `trace_rooms` or `weld_endpoints`) since none of these produce the target output.  
- **Un-tested:** Whether `cut_openings` could have been applied after earlier steps (e.g., after `weld_endpoints`) to generate `walls_with_openings`, but this was not attempted in the trajectory.  

**Alternative Explanations:**  
- The failure of `trace_rooms` might have been due to incomplete wall data (e.g., missing door positions) rather than a missing `cut_openings` step.  
- The required output might have been achievable through a different sequence of tools not explored in this instance.  

**Applicability:**  
- This skill applies to workflows where `cut_openings` is required to generate `walls_with_openings` but is omitted, leading to a failed deliverable.  
- It highlights the necessity of explicitly invoking `cut_openings` when the target output depends on it.
