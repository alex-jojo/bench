---
name: state-prediction-r04-h17
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationships
---

### Skill: Button Action Rules Based on Inspection Pair Relationships

**Supported Rules:**

1. **K1 (AB):**
   - **If relationship is indirect** (A and B connected via other stations): Pressing K1 **adds** the direct track **AB**.
   - **If relationship is direct** (AB already present): Pressing K1 **removes** AB.
   - *Evidence:* Step 2 (H17): A and B were indirectly connected via C → K1 added AB. Step 4 (H17): AB was direct → K1 would remove it (though not tested here).

2. **K2 (CD):**
   - **If relationship is disconnected** (C and D not connected): Pressing K2 **adds** the direct track **CD**.
   - **If relationship is direct** (CD present): Pressing K2 **removes** CD.
   - **If relationship is indirect** (C and D connected via B): Pressing K2 **removes** the intermediate track **BD** (part of the indirect path).
   - *Evidence:* Step 4 (H17): C and D disconnected → K2 added CD. Step 5 (H17): CD direct → K2 removed CD. Step 3 (H17): C and D indirectly connected via B → K2 removed BD.

3. **K3 (BE):**
   - **If relationship is direct** (BE present): Pressing K3 **removes** BE.
   - *Evidence:* Step 1 (H17): BE was direct → K3 removed it.
   - *Unresolved:* No evidence for indirect/disconnected cases.

**Unresolved Cases:**
- K2's behavior for indirect relationships with different intermediate tracks (e.g., not BD).
- K3's behavior for indirect/disconnected relationships.
- No confirmation of K1's behavior for disconnected relationships (though unlikely, as stations would be disconnected only if no path exists, which would require multiple steps to resolve).

**Conclusion:**  
The button actions depend on the pre-press relationship of the inspection pair. K1 and K2 follow consistent rules for direct and disconnected relationships, while K2's indirect-case behavior is tied to removing the intermediate track in the specific path observed. K3's rules are only partially confirmed.
