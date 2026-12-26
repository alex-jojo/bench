

```markdown
## Skill: Determine Relationship Before Button Press

**Rule:**  
For the pair associated with the pressed button (e.g., K1: AB, K2: CD, K3: BE), classify their relationship before the press as:  
- **Direct**: If the track between the pair exists in the current map.  
- **Indirect**: If the pair is not directly connected but is part of the same connected component via other tracks.  
- **Disconnected**: If no path exists between the pair.  

**Applicability:**  
This rule applies to all button presses in the instance. The classification depends on the current track map and the inspection_pairs mapping.  

**Unresolved Cases:**  
- **Indirect Path Ambiguity**: Determining if a path exists requires analyzing the entire track map. For example, in H15 (initial: AD, BC, BD), the pair CD is connected via B (BC and BD), so it is indirect. However, in H03 (initial: BD, CD), the pair AB is disconnected because A is isolated.  
- **Multiple Paths**: If the pair is connected via multiple routes (e.g., A-B-D-C for CD), the rule still classifies it as indirect.  

**Examples:**  
- **H01 (K2: CD)**: CD is present → **Direct**.  
- **H09 (K3: BE)**: BE is absent and E is isolated → **Disconnected**.  
- **H19 (K3: BE)**: BE is absent but connected via D (BD and DE) → **Indirect**.  

**Note:** This skill assumes the track map is fully known before the button press and relies on standard graph connectivity checks.  
```