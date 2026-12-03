---
name: state-prediction-r12-h07
description: |
  Skill: Track Relationship Classification Based on Button Press Effects
---

### Skill: Track Relationship Classification Based on Button Press Effects

#### **Supported Rules**  
1. **Direct Connection**: If the track between the assigned pair (e.g., K1: AB) exists **before** the button press, the relationship is **direct**.  
   - *Example*: In the second step, pressing K2 (CD) when CD is present results in a direct connection.  

2. **Indirect Connection**: If the track is absent but the stations are connected through other stations (e.g., A → D → B), the relationship is **indirect**.  
   - *Example*: In the seventh step, pressing K1 (AB) when AB is absent but A and B are connected via D results in an indirect relationship.  

3. **Disconnected**: If the track is absent and no other paths exist, the relationship is **disconnected**.  
   - *Example*: In the first step, pressing K1 (AB) when AB is absent and B is isolated results in a disconnected relationship.  

#### **Applicability**  
- The button press toggles only the specific track assigned to the button (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE).  
- The classification depends on the **current state of the map** before the press, including indirect paths via other tracks.  

#### **Unresolved Cases**  
- **Indirect Path Ambiguity**: If the map has multiple indirect paths (e.g., A → C → D → B), the relationship is still classified as indirect, even if the specific track is absent.  
- **Button Effects**: The button press only affects the assigned track, not other tracks. For example, pressing K1 (AB) does not alter CD or BE tracks.  

#### **Evidence from Trajectory**  
- **Trajectory H07**:  
  - **Step 1 (K1: AB)**: Before press, AB is absent and B is isolated → **disconnected**.  
  - **Step 2 (K2: CD)**: CD is present → **direct**.  
  - **Step 4 (K3: BE)**: BE is absent and B is isolated → **disconnected**.  
  - **Step 5 (K3: BE)**: BE is absent but B is connected to D and E is connected to D → **indirect**.  
  - **Step 7 (K1: AB)**: AB is absent but A and B are connected via D → **indirect**.  

#### **Workflow**  
[reuse skill: track-relationship-checker | when: map state and inspection pair | provides: direct/indirect/disconnected classification]  
- Use the `track-relationship-checker` to evaluate the current map state and inspection pair.  
- The result determines the relationship type (direct, indirect, disconnected) before the button press.  

#### **Verification**  
- Confirm the classification matches the current map state and inspection pair.  
- Validate that indirect paths are evaluated through all possible intermediate stations.  

#### **Constraints / Guardrails**  
- Assumes tracks are undirected (AB = BA).  
- Does not account for button press effects—only evaluates the current map state.  
- Requires a complete and accurate map state for reliable classification.  

#### **Output**  
- "direct" if the track exists  
- "indirect" if connected via other tracks  
- "disconnected" if no route exists
