---
name: dependency-r04-r03
description: |
  Provisional Skill: Expansion for Materialization (Revised)
---

### Provisional Skill: Expansion for Materialization

**Supported Rule**:  
[reuse skill: expand-group-for-output-materialization | when: deliverable targets group-expanded output | provides: direct expansion of store/account/period groups]. This replaces prior explicit expansion tool calls with a reuse reference to the shared pattern for output materialization.

**Applicability**:  
Applies when the target deliverable explicitly requires `store_expanded`, `account_expanded`, or `period_expanded` as standalone outputs. The shared skill handles the tool selection and execution based on the requested output type.

**Unresolved Cases**:  
- **Untested Possibilities**: The trajectory does not confirm whether prior expansions (e.g., `expand_store`/`expand_account`) are strictly necessary for `expand_period` in different configurations.  
- **Evidence-Ruled-Out Cases**: The example does not rule out scenarios where other expansions might be prerequisites in different contexts, but this case succeeded without them.

**Citations**:  
- Trajectory R03: The `expand_period` tool directly produced `period_expanded` (step 3), confirming the shared skill's validity for this use case.  
- Terminal success confirmed that the required output was met through the shared pattern.

**Note**: This revision delegates expansion logic to the shared skill while retaining task-specific validation that the deliverable explicitly requests a group-expanded output.
