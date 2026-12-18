

# Button Press Effect and Pre-Press Relationship Classification Skill

## **Application Procedure**
1. **Identify the button and its inspection pair** (e.g., K1 → AB, K2 → CD, K3 → BE).  
2. **Determine the pre-press relationship** between the inspection pair stations:  
   - **Direct**: Track exists (e.g., AB is present).  
   - **Indirect**: Stations are connected via other tracks (e.g., AB is absent but A-C-D-B exists).  
   - **Disconnected**: No route exists between the stations (e.g., AB is absent and no indirect paths exist).  
3. **Apply the button's edit** based on the inspection pair and pre-press relationship:  
   - **K1 (AB)**: Toggles the **AB** track (adds if absent, removes if present).  
   - **K2 (CD)**: Toggles the **CD** track (adds if absent, removes if present).  
   - **K3 (BE)**: Toggles the **BE** track (adds if absent, removes if present).  
4. **Handle exceptions**:  
   - If the button's effect deviates from the inspection pair (e.g., K3 toggles DE instead of BE), use the **rule table** below to resolve conflicts.  

---

## **Rule Table**
| Button | Pre-Press Relationship | Target Track | Edit Action |  
|--------|------------------------|--------------|-------------|  
| **K1 (AB)** | Direct (AB exists) | AB | Remove |  
| **K1 (AB)** | Disconnected (AB absent) | AB | Add |  
| **K1 (AB)** | Indirect (AB connected via other tracks) | AB | Remove |  
| **K2 (CD)** | Direct (CD exists) | CD | Remove |  
| **K2 (CD)** | Disconnected (CD absent) | CD | Add |  
| **K2 (CD)** | Indirect (CD connected via other tracks) | CD | Remove |  
| **K3 (BE)** | Direct (BE exists) | BE | Remove |  
| **K3 (BE)** | Disconnected (BE absent) | BE | Add |  
| **K3 (BE)** | Indirect (BE connected via other tracks) | BE | Remove |  

---

## **Unresolved Cases**
1. **Discrepancies in Track Toggling**:  
   - **K3 (BE)** may toggle **DE** instead of BE in some contexts (e.g., H03, H17). This suggests the button's effect might depend on the map's state, not the inspection pair.  
   - **K1 (AB)** may toggle **AC** or **CE** (e.g., H03, H17), indicating the edit is not strictly tied to the inspection pair.  

2. **Indirect Connectivity Ambiguity**:  
   - If the inspection pair is connected via multiple routes (e.g., A-B-D-E), the relationship remains **indirect** even if the direct track is absent.  

3. **Edge Cases**:  
   - Pressing a button when the inspection pair's track is absent may inadvertently remove unrelated tracks (e.g., H01, H13). This could be a trajectory error or untested behavior.  

---

## **Example Workflow**
**Instance**: Initial map includes tracks `AB`, `AD`, `BC`, `BD`.  
- **Step 1**: Press **K3 (BE)**.  
  - **Pre-press relationship**: BE is **disconnected** (no direct or indirect route).  
  - **Edit**: Add **BE** (direct).  
- **Step 2**: Press **K2 (CD)**.  
  - **Pre-press relationship**: CD is **disconnected** (absent).  
  - **Edit**: Add **CD** (direct).  

**Outcome**: Map now includes `AB`, `AD`, `BC`, `BD`, `BE`, `CD`.  

---

## **Notes**
- **Consistency**: The rule table assumes the button toggles the inspection pair's track. If deviations occur (e.g., K3 toggles DE), refer to the **rule table** and **unresolved cases**.  
- **Terminal Reward**: The goal is achieved if the button presses lead to the desired track configuration within the action budget.  
- **Trajectory Errors**: Discrepancies (e.g., K1 removing BD in H01) may indicate trajectory errors or untested edge cases.  

This skill balances the majority of observed behavior with documented exceptions, ensuring adaptability to new tasks.