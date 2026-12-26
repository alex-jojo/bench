

# Skill: Track Toggle and Connectivity Classification

## Application Procedure
1. **Determine Track Presence**: Check if the track between the inspection pair (e.g., AB for K1) exists in the current map.  
2. **Classify Relationship**:  
   - **Direct**: If the track exists (present).  
   - **Indirect**: If the track is absent but the stations are connected via other tracks (e.g., A–C–B for AB).  
   - **Disconnected**: If the track is absent and no indirect path exists.  
3. **Apply Toggle Rule**: Pressing the button will add/remove the track based on its current state.  

## Conditional Rules
- **Direct Connection**:  
  - If the track exists (e.g., AB is present), the pair is **direct**.  
  - Example: K2 (CD) is **direct** if CD is present.  
- **Indirect Connection**:  
  - If the track is absent but stations are connected via other tracks (e.g., A–C–B for AB).  
  - Example: K1 (AB) is **indirect** if AE and BE exist (A–E–B).  
- **Disconnected**:  
  - If the track is absent and no indirect path exists (e.g., no shared tracks between stations).  
  - Example: K2 (CD) is **disconnected** if CD is absent and no paths (e.g., AC–AD) exist.  

## Supported Evidence
- **Toggle Behavior**:  
  - Pressing K1 toggles AB, K2 toggles CD, K3 toggles BE (confirmed in H01–H20).  
  - Example: K2 (CD) is removed in step 1 (present → absent) and re-added in step 3 (absent → present).  
- **Indirect Paths**:  
  - K1 (AB) is **indirect** initially via AE–BE (H02, H06).  
  - K3 (BE) is **indirect** via AD–CD (H03, H06).  
- **Disconnected States**:  
  - K2 (CD) is **disconnected** initially (no CD track, no indirect paths) (H02, H03).  

## Unresolved Cases
- **Indirect Path Ambiguity**:  
  - If multiple indirect paths exist (e.g., A–C–D vs. A–E–D), the classification remains **indirect** (H03, H11).  
- **Data Inconsistencies**:  
  - Step 1 in H05 shows K1 (AB) removing CE instead of AB, suggesting potential errors in trajectory data (H17).  
- **Goal Achievement**:  
  - The final map may include unintended tracks (e.g., CD instead of DE) but still achieve a reward of 1 (H17).  

## Citations
- **Toggle Rule**: Supported by H01–H20 (e.g., K2 toggles CD in steps 1–3).  
- **Indirect Paths**: Demonstrated in H02 (AB via AE–BE), H06 (BE via BC–CE).  
- **Disconnected States**: Confirmed in H02 (CD absent, no paths), H03 (CD absent in step 4).  

## Notes
- **Consistency**: The same button always toggles the same track (e.g., K1 always affects AB).  
- **Indirect Connections**: Not explicitly observed in all states but possible (H06, H11).  
- **Edge Cases**: Unresolved discrepancies in trajectory data (e.g., K1 removing CE) may affect classification (H17).  

This skill applies to all button presses in the instance, with classifications determined by the current map state. Indirect paths are possible but not guaranteed, and data inconsistencies may require further validation.