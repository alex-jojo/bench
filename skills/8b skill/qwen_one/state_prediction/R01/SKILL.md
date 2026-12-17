

### Skill: Track Toggle Based on Inspection Pair Relationship

**Rules:**  
For any button press, determine the relationship between its inspection pair (e.g., K1: AB, K2: CD, K3: BE) as follows:  
1. **Direct**: If the direct track (e.g., AB) exists in the current map.  
2. **Indirect**: If no direct track exists but there is a path through other stations (e.g., A-C-B).  
3. **Disconnected**: If neither direct nor indirect connectivity exists.  

**Action:**  
Press the button to **toggle** the direct track between the pair. If the track exists, it is removed; if absent, it is added.  

**Applicability:**  
- Applies to all buttons (K1, K2, K3) and their respective pairs.  
- Works across all states, as the same button always toggles the same track.  

**Unresolved Cases:**  
- Indirect paths may require complex connectivity checks (e.g., A-B-C-D-E). The skill assumes the existence of such paths if the stations are connected via any sequence of tracks.  

**Examples from Trajectories:**  
- **H01 (K3: BE)**: Before press, BE exists → direct → removed (disconnected).  
- **H02 (K3: BE)**: Before press, BE absent → disconnected → added (direct).  
- **H03 (K2: CD)**: Before press, CD exists → direct → removed (disconnected).  

This skill enables predicting the track map after one button press by first classifying the pre-press relationship and applying the toggle.