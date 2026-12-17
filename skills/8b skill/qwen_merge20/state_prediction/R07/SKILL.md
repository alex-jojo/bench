

# Button Action and Pre-Press Relationship Classification Skill

## Application Procedure
1. **Identify the button's inspection pair** (e.g., K1 → AB, K2 → CD, K3 → BE).  
2. **Check the presence of the inspection pair's track** in the `before` state:  
   - **Direct**: Track exists (e.g., AB is present).  
   - **Indirect**: Stations are connected via other tracks (e.g., BE is connected via BD and DE).  
   - **Disconnected**: No track or indirect path exists (e.g., BE is absent and E is isolated).  
3. **Apply the toggle action** for the inspection pair's track:  
   - **Add** the track if absent.  
   - **Remove** the track if present.  
4. **Handle unresolved cases** where the button's effect diverges from the inspection pair (e.g., K3 toggling DE instead of BE).  

---

## Conditional Rules

| Button | Pre-Press Relationship | Action | Target Track | Notes |
|--------|------------------------|--------|--------------|-------|
| **K1 (AB)** | Direct (AB exists) | Toggle | AB | Observed in H06, H14, H16. |
| **K1 (AB)** | Disconnected (AB absent) | Toggle | AB | Observed in H06, H14. |
| **K2 (CD)** | Direct (CD exists) | Toggle | CD | Observed in H04, H16. |
| **K2 (CD)** | Disconnected (CD absent) | Toggle | CD | Observed in H04, H16. |
| **K3 (BE)** | Direct (BE exists) | Toggle | BE | Observed in H14, H16. |
| **K3 (BE)** | Disconnected (BE absent) | Toggle | BE | Observed in H14, H16. |

---

## Unresolved Cases

1. **K3 (BE) Edge Case**:  
   - **Observed in H17**: Pressing K3 adds **DE** instead of **BE**.  
   - **Possibility**: The button may target tracks connected to the second station in the inspection pair (e.g., E for BE).  
   - **Action Required**: Validate if the rule is context-dependent (e.g., based on map state) or a trajectory error.  

2. **K1 (AB) Discrepancy**:  
   - **Observed in H20**: Pressing K1 adds **CE** instead of **AB**.  
   - **Possibility**: The button may prioritize tracks connected to the first station in the inspection pair (e.g., A for AB).  
   - **Action Required**: Confirm if this is a consistent rule or an exception.  

3. **Indirect Path Ambiguity**:  
   - **Observed in H08**: If multiple indirect routes exist (e.g., A-B-D-E and A-C-D-E), the relationship remains **indirect**.  
   - **Action Required**: Ensure the agent accounts for all possible paths when classifying indirect connections.  

---

## Example Workflow

**Scenario**: Pressing **K3 (BE)** when BE is disconnected.  
1. **Check BE's presence**: No track exists, and E is isolated → **Disconnected**.  
2. **Apply action**: Toggle BE → **Add BE**.  
3. **Result**: BE becomes **direct**.  

**Scenario**: Pressing **K3 (BE)** when BE is directly connected.  
1. **Check BE's presence**: Track exists → **Direct**.  
2. **Apply action**: Toggle BE → **Remove BE**.  
3. **Result**: BE becomes **disconnected** (unless indirect paths exist).  

---

## Notes
- **Consistency**: The button's effect is deterministic per inspection pair, but edge cases (e.g., K3 toggling DE) require validation.  
- **Terminal Reward**: If the goal is achieved (e.g., all required tracks present), the sequence of toggles is valid.  
- **Trajectory Errors**: Discrepancies (e.g., K2 removing AD instead of CD) may indicate unobserved rules or errors.  

This skill applies to all instances where the inspection pair and toggle rules are consistent, with exceptions noted for further testing.