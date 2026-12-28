---
name: state-prediction-r01-h08
description: |
  The inspection pairs and their pre-press relationships are as follows:
---

The inspection pairs and their pre-press relationships are as follows:

- **K1 (AB):** Direct (AB is present in the initial tracks).  
  **Edit:** Remove AB (since direct tracks are removed when pressed).  

- **K2 (CD):** Direct (CD is present in the initial tracks).  
  **Edit:** Remove CD (since direct tracks are removed when pressed).  

- **K3 (BE):** Disconnected (BE is not present in the initial tracks).  
  **Edit:** Add BE (since disconnected pairs are added when pressed).  

**Skill Output:**  
The button `K1` (AB) removes the direct track AB, `K2` (CD) removes the direct track CD, and `K3` (BE) adds the track BE when the relationship is disconnected. The initial track map includes AB, AC, AD, BD, CD, CE, DE. After the edits, the tracks are updated accordingly. The final goal (AD, BD, BE, CE) is achieved by adding BE via K3.  

**Rules Supported:**  
- Direct relationships (AB, CD) trigger removal of the track.  
- Disconnected relationships (BE) trigger addition of the track.  
- The same button and relationship always select the same edit.  

**Unresolved Cases:**  
- The trajectory includes conflicting steps (e.g., removing BE when it’s not present), but the final goal is achieved through consistent edits.  
- The exact effect of K1 and K2 depends on the pre-press state, which is validated by the final goal.
