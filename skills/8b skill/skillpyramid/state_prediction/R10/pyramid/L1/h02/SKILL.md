---
name: state-prediction-r10-h02
description: |
  Skill: Button Effect Rules and Relationship Classification with Track Presence Check
---

### Skill: Button Effect Rules and Relationship Classification with Track Presence Check

#### **Supported Rules**
1. **Button K1 (AB)**:  
   - **Action**: Toggles the track **AE**.  
     - *Observation*: Pressing K1 in step 1 adds AE (initial tracks: AE, DE → after: AB, AE, DE).  
     - *Observation*: Pressing K1 in step 4 removes AE (before: AB, AC, AE, BE, DE → after: AB, AC, BE, DE).  
   - **Rule**: Pressing K1 toggles the existence of the track **AE**.  

2. **Button K3 (BE)**:  
   - **Action**: Toggles the track **BE** or **AC** depending on the context.  
     - *Observation*: Pressing K3 in step 2 adds BE (before: AB, AE, DE → after: AB, AE, BE, DE).  
     - *Observation*: Pressing K3 in step 3 adds AC (before: AB, AE, BE, DE → after: AB, AC, AE, BE, DE).  
   - **Rule**: Pressing K3 toggles **BE** initially, then **AC** in subsequent steps. This suggests contextual dependency (e.g., based on existing tracks).  

#### **Pre-Press Relationship Classification**
- **For K1 (AB)**:  
  ```text
  [reuse skill: track-presence-check | when: initial map state | provides: direct/disconnected]
  ```  
  - **Before pressing K1 in step 1**:  
    - **Result**: "disconnected" (AB not in initial tracks: ["AD", "AE", "BC", "DE"]).  
  - **Before pressing K1 in step 4**:  
    - **Result**: "disconnected" (AB not in initial tracks).  

- **For K3 (BE)**:  
  ```text
  [reuse skill: track-presence-check | when: initial map state | provides: direct/disconnected]
  ```  
  - **Before pressing K3 in step 2**:  
    - **Result**: "disconnected" (BE not in initial tracks).  
  - **Before pressing K3 in step 3**:  
    - **Result**: "disconnected" (BE not in initial tracks).  

#### **Unresolved Cases**
- **K3's Dual Behavior**:  
  - Pressing K3 toggles **BE** and **AC** in different contexts. This could imply the button's edit depends on the current map state, which is not explicitly defined in the rules.  
- **K1's Track Target**:  
  - The inspection pair AB is unrelated to the track AE being toggled. This suggests the inspection pair may not directly map to the track being edited, contradicting the problem statement.  

#### **Evidence from Trajectory H02**
- **Step 1**: K1 adds AE (direct relationship for AE, but AB remains disconnected).  
- **Step 4**: K1 removes AE (direct relationship for AE, but AB remains disconnected).  
- **Step 2**: K3 adds BE (disconnected → direct for BE).  
- **Step 3**: K3 adds AC (disconnected → direct for AC).
