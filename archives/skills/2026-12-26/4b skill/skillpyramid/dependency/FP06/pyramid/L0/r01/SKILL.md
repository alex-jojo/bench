---
name: dependency-fp06-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
`resolve_door_positions` is the correct tool to locate scheduled openings in model coordinates, as it produces the required output `door_positions` when executed after preparing wall axes, split intersections, and wall networks.  

**Observations Establish:**  
- The trajectory confirms that `resolve_door_positions` is the only step generating `door_positions` (required output).  
- All prior steps (calibrate_mosaic, extract_wall_axes, split_intersections, weld_endpoints) are prerequisites for this tool, as they populate the necessary inputs (wall_axes, split_axes, wall_network).  
- The tool succeeds in producing `door_positions` with no irreversible failures, leading to successful publication.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested:** Could there be an alternative tool (e.g., `cut_openings`) to derive door positions without resolving them?  
- **Ruled Out:** The required output `door_positions` is explicitly produced only by `resolve_door_positions`, as no other tool in the trajectory generates this artifact.  

**Alternative Explanations:**  
- The success of `resolve_door_positions` depends on the prior steps preparing the wall network, which is validated by the available_outputs list after each step.  
- The tool’s effectiveness is not contingent on unverified assumptions, as its output is directly tied to the model’s coordinate system (implied by the `model coordinates` target).  

**Trajectory ID:** `R01`  
**Key Rule:** `resolve_door_positions` is mandatory for delivering `door_positions` when wall axes, split intersections, and wall networks are confirmed.
