---
name: multi-select-gb04-r12
description: |
  Provisional Gift-Packing Skill (Instance: `R12`)
---

### Provisional Gift-Packing Skill (Instance: `R12`)

#### **Item Inclusion Conditions**  
Based on the failed attempt in `R12` (order attributes: `birthday=false`, `member=false`, `first_order=false`, `gift_wrap=false`, `courier=true`), the following observations establish constraints:

- **`a` (Tea)**:  
  - **Reward**: First pack earned **1 point**.  
  - **Observation**: Likely **required** under this profile.  

- **`b` (Cookies)**:  
  - **Reward**: First pack earned **1 point**.  
  - **Observation**: Likely **required** under this profile.  

- **`c` (Birthday card)**:  
  - **Reward**: First pack earned **0 points**.  
  - **Observation**: **Not required** (birthday is false).  

- **`d` (Tasting sample)**:  
  - **Reward**: First pack earned **0 points**.  
  - **Observation**: **Not required** (no evidence of necessity in this profile).  

- **`e` (Decorative ribbon)**:  
  - **Reward**: First pack earned **0 points**.  
  - **Observation**: **Not required** (gift_wrap is false).  

- **`f` (Extra cushioning pad)**:  
  - **Observation**: Not packed in this attempt.  
  - **Uncertainty**: No evidence for or against inclusion.  

- **`x` (Brand sticker)**:  
  - **Observation**: Not packed in this attempt.  
  - **Uncertainty**: No evidence for or against inclusion.  

- **`y` (Coaster)**:  
  - **Reward**: First pack earned **0 points**.  
  - **Observation**: **Not required** (no evidence of necessity in this profile).  

---

#### **Packing and Sealing Procedure**  
1. **Pack required items**:  
   - Confirm `a` (Tea) and `b` (Cookies) are included (based on rewards in this profile).  
   - Exclude `c`, `d`, `e`, and `y` (no reward for first pack).  

2. **Seal**:  
   - Call `seal()` only when the box contains **exactly one unit of required items** (e.g., `a` and `b`) and **no unneeded items**.  

---

#### **Unresolved Uncertainty**  
- **`f` (Extra cushioning pad)** and **`x` (Brand sticker)**:  
  - No evidence in this trajectory to determine inclusion conditions.  
  - **Untested possibility**: May be required under other attributes (e.g., `courier=true`).  
  - **Evidence rules out**: Not required in this specific profile.  

- **Single example limitation**:  
  - A single trajectory cannot confirm or refute always/never rules.  
  - Alternative explanations (e.g., `d` or `y` required under different attributes) remain plausible.  

---

#### **Cited Trajectory**  
- **`R12`**:  
  - Final box: `["b", "d", "e", "y", "a", "c"]` (task_success: **false**).  
  - Rewards: `a`, `b` earned **1**; others earned **0**.  

--- 

**Note**: This skill is provisional and must be validated against additional trajectories.
