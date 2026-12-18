

## Track Edit Rules

### Button K1 (AB)
- **Direct**: Remove AB
- **Indirect/Disconnected**: Add AB
- **Disconnected**: Add AE

### Button K2 (CD)
- **Direct**: Remove CD
- **Indirect/Disconnected**: Add CD
- **Disconnected**: Add DE

### Button K3 (BE)
- **Direct**: Remove BE
- **Indirect/Disconnected**: Add BE
- **Disconnected**: Add AE

**Relationship Classification**: Pre-press state determines relationship via:
1. Direct: Track exists between pair
2. Indirect: Connected via other stations
3. Disconnected: No path exists

**Precedence**: Check relationship first (disconnected > indirect > direct). Always modify exactly one track per button press.

## Required Tracks
- **AE**: Mandatory for direct connectivity between A and E
- **DE**: Mandatory for direct connectivity between D and E

## Rule: Toggle Logic
- If inspection pair is directly connected: remove track
- Else: add track
- Disconnected states additionally add AE (K1/K3) or DE (K2) to establish connectivity
