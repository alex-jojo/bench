

**Skill: Button Toggle Rule**  
- **Applicability**: When pressing a button associated with an inspection pair (K1: AB, K2: CD, K3: BE).  
- **Rule**: The button toggles the direct track between the two stations in the inspection pair. The relationship before the press is:  
  - **Direct**: If the direct track exists.  
  - **Indirect**: If the direct track does not exist but there's a path through other tracks.  
  - **Disconnected**: If no path exists through other tracks.  
- **Effect**: Pressing the button adds the track if absent (disconnected or indirect) or removes it if present (direct).  

**Derived from Trajectories**:  
- **K1 (AB)**: In H03, pressing K1 adds AB when the direct track is absent but A and B are indirectly connected via E. In H05, pressing K1 adds AB when the direct track is absent but A and B are indirectly connected via D/E.  
- **K2 (CD)**: In H01, pressing K2 adds CD when the direct track is absent but C and D are indirectly connected via B/E.  
- **K3 (BE)**: In H01, pressing K3 removes BE when the direct track exists, making B and E indirectly connected via C/D.  

**Unresolved Cases**:  
- If multiple paths exist (e.g., A-B and A-C), the relationship remains **direct** if the track exists, regardless of other routes.  
- If the inspection pair’s stations are disconnected but the button’s track is toggled, the effect depends on the toggle (add/remove).  

This skill applies the toggle rule based on pre-press connectivity, as observed in trajectories H01–H05 and H15.