# SeaTraffic Studio

**Program version: 3.5 — standalone distribution**

SeaTraffic Studio is the optional configuration and route editing application for SeaTraffic on X-Plane 12. Studio configures; SeaTraffic delivers. You do not need Studio to use the standard SeaTraffic plugin with its supplied legacy vessel fleet and routes.

Studio manages routes, regions, timetables, vessel catalogues and assignments, docking settings, lighting, smoke, wakes and visibility. It previews configurations and deploys them to an existing SeaTraffic installation. All fourteen vessel categories in SeaTraffic v3.5 are supported. Studio does not install or replace the plugin executable.

## Companion applications

- **[SeaTraffic for X-Plane 12](https://github.com/kartingkid/SeaTraffic-XP12)** — the simulator plugin. SeaTraffic v3.5.1 was a distribution-only cleanup; the accepted plugin and Studio functionality remain at v3.5.
- **[SeaTraffic-compatible Little Xpconnect 1.4.5-r1](https://github.com/kartingkid/SeaTraffic-XP12/releases/tag/connector-1.4.5-r1)** — optional connector for displaying SeaTraffic vessels in Little Navmap. It uses Little Xpconnect 1.4.5 and aTools 4.2.5, and was tested with Little Navmap and Little Navconnect 3.2.5 on Linux. Install it only if this integration is wanted; it is not required to run Studio or SeaTraffic.
- **XP Ship Studio** — optional independent FSX MDL to X-Plane OBJ8 model converter. Use its own distribution and instructions if conversion is required; Studio can import suitable existing OBJ8 models without it. No FSX models or textures are supplied with the converter. Convert and distribute only assets for which you have permission.

## Installation

Studio has been developed and tested on Debian 13 using Python 3.13.5. Python with Tkinter support is required. Download or clone this Studio repository into a writable directory, separate from the X-Plane plugins directory. If installing on Debian with the system Python, the distribution's Python venv and Tk packages may be required.

From the Studio directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python seatraffic_gui.py
```

The first start of a fresh copy creates local working data from the approved files under `defaults/`. The intended starter catalogue contains 18 vessels, with Worldwide and Great Britain regional collections. The defaults are starting data, not a replacement for your personal configuration.

Existing installations retain their own workspace, regions and lighting. If either an existing workspace or region directory is present, Studio does not initialise or repair it automatically. If you need to import a compatible plugin installation, use **Import / Export → Import plugin workspace…** and review the destination and backup information. Use only one Studio instance at a time.

Internet access is needed for uncached online maps and OpenStreetMap route downloads. The illustrated Help system is available offline.

## Local data and updates

| Location | Purpose |
|---|---|
| `defaults/workspace/`, `defaults/regions/` | Reviewed starter fleet and route resources |
| `defaults/lighting/` | Reviewed starter lighting profiles and masks |
| `workspace/`, `regions/` | Your working vessel catalogue and route configurations |
| `lighting/` | Application modules plus your working lighting data |
| `backups/` | Deployment/recovery backups |
| `incoming_vessels/`, `additional vessels/` | Personal models and import resources, when used |
| `~/.seatraffic_gui/` | Personal settings and cached map tiles (unless a custom settings directory is set) |

Close Studio before updating or backing up its files. Back up your workspace, regions, personal lighting, vessel resources and settings. Update the application within its existing directory without replacing working data. Do not copy the defaults over an existing workspace.

For Git users, the tracked application and default resources are separate from ignored working data. Git is not a backup of ignored files. Keep a separate backup of your personal data. Additional local files should be reviewed before committing or publishing.

## Getting started

1. Open Studio and inspect the active workspace, vessel catalogue and regions.
2. Install the SeaTraffic plugin separately if you intend to deploy to X-Plane.
3. Select a route, configure its settings and assign a suitable vessel where required.
4. Preview, save and validate your configuration.
5. Close X-Plane. Use the appropriate action in the **Deployment** menu, then select and confirm the intended installed plugin directory.
6. Restart X-Plane and check the result.

New vessels require both registered vessel resources and route assignments. Use **Deploy vessel resources only…** and **Deploy route configuration only…** when appropriate, or use the full workspace deployment after reviewing its scope. A model must be registered and enabled before use; importing a model alone does not create a route.

## Documentation

- [Studio user guide](docs/STUDIO_USER_GUIDE.md)
- [Documentation index](docs/README.md)
- In Studio: **Help → Complete User and Technical Manual**, including the current feature supplements.

See [LICENSING.md](LICENSING.md) and [LICENSE.md](LICENSE.md). Software, artwork, route data and external components retain their applicable separate terms.
