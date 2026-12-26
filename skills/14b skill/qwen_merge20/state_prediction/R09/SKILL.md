

# Button Press Track Edit Skill for Instance R09

## Application Procedure
1. **Identify the inspection pair** (AB, CD, or BE) for the pressed button (K1, K2, or K3).
2. **Determine the pre-press relationship** of the inspection pair:
   - *Direct*: A direct track exists between the pair.
   - *Indirect*: No direct track, but connected via other stations.
   - *Disconnected*: No route exists between the pair.
3. **Apply the rule** based on the button and relationship:
   - Use the **supported rules** below for the inspection pair's relationship.
   - If the relationship is **indirect** and the rule specifies a target track, remove that track **from the indirect path**.
   - For **unresolved cases**, use the **most frequently observed behavior** (e.g., K3 removes AD when BE is indirect).

---

## Conditional Rules

### **K1 (AB)**
| Relationship | Action | Target Track |
|--------------|--------|--------------|
| **Disconnected** | Add the direct track **AB** | N/A |
| **Indirect** | Add the direct track **AB** | N/A |
| **Direct** | Add a track **connected to A or B** (e.g., **DE**) | *Unresolved: Target track varies (e.g., DE, AE)* |

### **K2 (CD)**
| Relationship | Action | Target Track |
|--------------|--------|--------------|
| **Disconnected** | Add a track **connected to C or D** (e.g., **BD**) | *Most common: BD* |
| **Indirect** | Add a track **connected to C or D** (e.g., **AC**) | *Most common: AC* |
| **Direct** | Remove the track **CD** | N/A |

### **K3 (BE)**
| Relationship | Action | Target Track |
|--------------|--------|--------------|
| **Disconnected** | Add the direct track **BE** | N/A |
| **Indirect** | Remove a track **from the indirect path** (e.g., **AD**) | *Most common: AD* |
| **Direct** | Remove the track **BE** | N/A |

---

## Unresolved Cases
- **K1 (AB)**: When AB is *direct*, the target track to add (e.g., DE) is not consistently determined. Some sources suggest adding DE, while others imply removing AB (unconfirmed).
- **K2 (CD)**: When CD is *indirect*, the target track to add (e.g., AC or BD) depends on the map state and is not universally defined.
- **K3 (BE)**: When BE is *indirect*, the exact track to remove (e.g., AD, AE, DE, BC) varies across observations. No rule specifies a unique target.

---

## Notes
- **Indirect Relationship Handling**: For indirect relationships, the button edits a track **on the indirect path** (e.g., AD for BE via A-D-E).
- **Unconfirmed Rules**: Rules for K1 (direct) and K2 (indirect) are based on observed patterns but require further validation.
- **Consistency**: The rules for K2 (direct) and K3 (disconnected/direct) are consistently supported across trajectories.