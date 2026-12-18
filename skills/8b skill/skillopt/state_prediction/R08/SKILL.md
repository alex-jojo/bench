

## Rule: Relationship Classification
- **Direct**: Track exists between stations
- **Indirect**: Stations connected via other tracks
- **Disconnected**: No route connects stations

## Rule: K1 (AB) Edit
- If relationship is **direct** (AB exists): Remove BD
- If relationship is **indirect** (no direct AB but connected via others): Add AC
- If relationship is **disconnected** (no route between A and B): Add AB

## Rule: K2 (CD) Edit
- If relationship is **direct** (CD exists): Remove BE
- If relationship is **indirect** (no direct CD but connected via others): Add CE
- If relationship is **disconnected** (no route between C and D): Add CD

## Rule: K3 (BE) Edit
- If relationship is **direct** (BE exists): Remove BC
- If relationship is **indirect** (no direct BE but connected via others): Add DE
- If relationship is **disconnected** (no route between B and E): Add BE
