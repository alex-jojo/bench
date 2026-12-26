---
name: dependency-r04-r03
description: |
  Provisional Skill: Period Expansion Dependency
---

### Provisional Skill: Period Expansion Dependency

**Observed Rule**:  
To materialize the period key on records (achieve `period_expanded`), the `expand_period` tool must be applied **after** expanding store and account groups. This sequence ensures prerequisite outputs (`source_rows`) are available for publication.  

**Applicability**:  
- **Established**: In this instance, `expand_store` → `expand_account` → `expand_period` was required to unlock `source_rows` and meet the deliverable.  
- **Untested Possibilities**: Alternative sequences (e.g., expanding period first) or bypassing expansions via other tools (e.g., `map_lines`) are not ruled out.  
- **Ruled Out**: The evidence confirms that **without `expand_period`**, the required output `period_expanded` would not be achieved.  

**Unresolved Cases**:  
- Whether `expand_period` alone could suffice if `source_rows` were already present.  
- If other tools (e.g., `map_lines`) could indirectly enable period key materialization.  

**Trajectory Support**:  
- **R03**: `expand_store`, `expand_account`, and `expand_period` were sequentially applied, leading to `period_expanded` and successful publication.  

**Note**: This rule applies to this instance but cannot be generalized as an "always" rule without further testing.
