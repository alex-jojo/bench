

### Reusable Skill for Device Selection

**Supported Rules:**
1. **Always Enable:**  
   - `a` (Main lighting) and `b` (Door occupancy sign) are required in all cases, regardless of other attributes.

2. **Conditional Requirements:**  
   - **`c` (Projector):** Required if `presentation` is true.  
   - **`d` (Video conferencing terminal):** Required if `remote_attendees` is true **or** `breakout_groups` is true.  
   - **`f` (Shared whiteboard link):** Required if `breakout_groups` is true.  
   - **`x` (Background music):** Required if `remote_attendees` is true.  
   - **`y` (Decorative lights):** Required if `training` is true.  

**Unresolved Cases:**  
- **Training sessions with no breakout groups or remote attendees:**  
  - In R19, `y` (decorative lights) was not enabled despite `training` being true. This contradicts the rule for `y`.  
  - Similarly, `f` (shared whiteboard link) is not consistently required for breakout groups (e.g., R06).  

**Applicability:**  
- **`a` and `b`** are always required.  
- **`c`, `d`, `f`, `x`, and `y`** depend on specific attributes, but exceptions exist (e.g., `y` in R19).  

**Example:**  
For a request with `large_meeting`, `remote_attendees`, `training`, and `presentation`, enable `a`, `b`, `c`, `d`, `x`, and `y`.  

**Citations:**  
- R01: `a`, `b`, `d` (remote_attendees → `d`).  
- R07: `c` (presentation → `c`), `d` (breakout_groups → `d`).  
- R19: `c` (presentation → `c`), `d` (training → `d`), but `y` not enabled.  

This skill balances observed patterns with exceptions, prioritizing consistency across successful cases.