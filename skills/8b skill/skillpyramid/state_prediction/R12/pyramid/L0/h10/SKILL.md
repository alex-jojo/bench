---
name: state-prediction-r12-h10
description: |
  Skill: Button Effects Based on Pre-Press Relationships
---

### Skill: Button Effects Based on Pre-Press Relationships

**Supported Rules:**
1. **K1 (AB):**  
   - **Pre-Press Relationship:** Disconnected (no direct track, no indirect route).  
   - **Effect:** Adds track **AE**.  
   - **Applicability:** When AB is disconnected, pressing K1 introduces AE, creating a new connection between A and E.  

2. **K2 (CD):**  
   - **Pre-Press Relationship:** Direct (track CD exists).  
   - **Effect:** Removes track **CD**.  
   - **Applicability:** When CD is directly connected, pressing K2 eliminates the track, disconnecting C and D.  

3. **K3 (BE):**  
   - **Pre-Press Relationship:** Disconnected (no direct track, no indirect route).  
   - **Effect:** Adds track **BD**.  
   - **Applicability:** When BE is disconnected, pressing K3 introduces BD, connecting B to D.  

**Unresolved Cases:**  
- **K3 (BE):**  
  - When BE is indirectly connected (e.g., via other tracks), pressing K3 removes track **CE** (observed in step 4). This suggests K3 toggles **CE** under indirect relationships, but the rule is inconsistent with the earlier pattern. Further evidence is needed to generalize.  

**Observations from Trajectory H10:**  
- **Step 1 (K1):** AB is disconnected → AE added.  
- **Step 2 (K2):** CD is direct → CD removed.  
- **Step 3 (K3):** BE is disconnected → BD added.  
- **Step 4 (K3):** BE is indirect (via D-A-E) → CE removed.  

**Key Insight:**  
Button actions depend on the pre-press relationship between their inspection pair. Direct relationships (e.g., CD) are removed, while disconnected pairs (e.g., AB, BE) are resolved by adding tracks (AE, BD). Indirect relationships (e.g., BE via D-A-E) may trigger removal of unrelated tracks (CE), indicating context-dependent behavior.  

**Note:** The skill assumes K3 toggles **BD** for disconnected pairs and **CE** for indirect pairs, but this requires further validation.
