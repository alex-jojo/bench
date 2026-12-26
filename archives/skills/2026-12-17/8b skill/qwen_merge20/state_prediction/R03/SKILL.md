

```markdown
# Button Edit Rules and Track Map Prediction Skill

## Application Procedure

1. **Identify the Button and Inspection Pair**  
   - Determine the button (K1, K2, K3) and its assigned inspection pair (AB, CD, BE).

2. **Classify Pre-Press Relationship**  
   - **Direct**: The track between the inspection pair exists in the initial map.  
   - **Indirect**: The track is absent, but stations are connected via other tracks.  
   - **Disconnected**: The track is absent, and no alternative path exists.  

   *Example*: For K3 (BE), check if BE exists (direct), or if B and E are connected via other tracks (indirect), or if no path exists (disconnected).

3. **Apply Button Action**  
   - Toggle the inspection pair's track:  
     - **Add** if absent.  
     - **Remove** if present.  
   - Leave all other tracks unchanged.  

4. **Update Track Map**  
   - Reflect the toggle result in the map.  

---

## Conditional Rules

| Button | Inspection Pair | Pre-Press Relationship | Action | Resulting Track State |
|--------|------------------|-------------------------|--------|------------------------|
| K1     | AB               | Direct (AB exists)      | Remove AB | AB removed |
| K1     | AB               | Indirect (connected via AD/BD) | Remove AB | AB removed |
| K1     | AB               | Disconnected (no path)  | Add AB | AB added |
| K2     | CD               | Direct (CD exists)      | Remove CD | CD removed |
| K2     | CD               | Indirect (connected via AE/DE) | Remove CD | CD removed |
| K2     | CD               | Disconnected (no path)  | Add CD | CD added |
| K3     | BE               | Direct (BE exists)      | Remove BE | BE removed |
| K3     | BE               | Indirect (connected via BC/DE) | Remove BE | BE removed |
| K3     | BE               | Disconnected (no path)  | Add BE | BE added |

---

## Unresolved Cases

- **Indirect Path Ambiguity**: If the inspection pair’s track is absent but stations are connected via other tracks (e.g., A→D→B for AB), classify as **indirect**.  
- **Button-Specific Edits**: All buttons strictly toggle their inspection pair’s track (e.g., K3 always toggles BE).  
- **Track Removal/Adding**: The toggle operation only affects the inspection pair’s track, not other tracks.  

---

## Example: Pressing K3 (BE)

- **Initial Map**: AB, AD, BC, BE, CD, DE  
- **Pre-Press Relationship**: BE exists → **Direct**  
- **Action**: Remove BE  
- **Resulting Map**: AB, AD, BC, CD, DE  

---

## Notes

- **Consistency**: The same button always toggles the same track (e.g., K3 always toggles BE).  
- **Track Preservation**: Only the inspection pair’s track is modified; others remain unchanged.  
- **Goal Alignment**: The terminal reward (0 or 1) depends on whether the goal tracks are achieved post-edit.  

This skill ensures accurate prediction of the track map after a single button press, adhering to the rules and resolving ambiguities based on the initial state and inspection pair relationships.
```