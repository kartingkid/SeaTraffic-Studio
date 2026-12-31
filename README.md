# SeaTraffic Studio v3.6

Standalone Python/Tk configurator for [SeaTraffic for X-Plane 12](https://github.com/kartingkid/SeaTraffic-XP12).
Studio configures; SeaTraffic delivers.

## Install or upgrade

Download this independent repository with Code → Download ZIP, then extract it.
Install Python with Tk support. In the extracted folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python seatraffic_gui.py
```

On a first launch, the approved files in defaults/ initialise the workspace,
regions and lighting seeds. Existing workspace and regions are preserved.
For an upgrade, back up your complete existing Studio workspace, regions,
lighting, catalogue, models, settings and assignments. Replace application
source only; never overwrite personal data with sample files.

## SeaTraffic v3.6

15 vessel categories including Sailing vessel (sail). Review the imported
OBJ8, vessel dimensions, speed, wakes and route assignment before deployment.
Use the matching v3.6 runtime binary and atlas; optionally use the separately
published [Little Xpconnect 1.4.5-r2](https://github.com/kartingkid/SeaTraffic-XP12/releases/tag/connector-1.4.5-r2)
for Little Navmap. The prior public sample fleet is unchanged; no sailing
model or personal route is supplied.

- [Sailing vessel supplement](docs/SeaTraffic-v3.6-Sailing-Vessel-Supplement.pdf)
- [15-category X-Plane map symbols](docs/SeaTraffic-v3.6-Map-Symbols.png)
- [Studio user guide](docs/STUDIO_USER_GUIDE.md)
- [Optional XP Ship Studio converter](https://github.com/kartingkid/XP-Ship-Studio)

The historical v3.5 in-application Help entry remains unchanged. Current
sailing information is in the v3.6 supplement.

Tested on Debian 13 with Python 3.13.5 and X-Plane 12. See the existing licence
and attribution files; respect model licences when importing.
