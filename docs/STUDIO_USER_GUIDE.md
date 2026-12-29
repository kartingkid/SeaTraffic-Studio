# SeaTraffic Studio — User guide v3.5

Studio is the optional configuration application for SeaTraffic for X-Plane 12. The runtime is installed separately. SeaTraffic v3.5.1 was a distribution-only cleanup; the accepted Studio and plugin programs remain at v3.5.

For Python installation and startup commands, see the [root README](../README.md). For detailed workflows see the [Edition 3 manual](SeaTraffic-User-and-Technical-Manual-Edition-3.pdf) and the current [documentation index](README.md).

## 1. Initialise your workspace

On the first start of a fresh standalone distribution, Studio copies the approved starter workspace, regions and lighting data from `defaults/` to their operational locations. The intended starter data includes the 18-vessel catalogue and two saved regions (Worldwide and Great Britain). All fourteen SeaTraffic v3.5 vessel categories are supported.

Existing workspace or region directories are deliberately not overwritten or repaired by startup. Keep your personal files separate from the distributed defaults. A partial or damaged existing installation requires manual review; do not delete your working data simply to trigger first-run initialisation.

If you want Studio to use an existing compatible SeaTraffic plugin configuration instead, choose **Import / Export → Import plugin workspace…**, select the complete plugin folder and review the source and destination. This imports configuration and associated resources into the local workspace; it does not deploy to X-Plane. Back up existing work before importing a replacement workspace.

Install SeaTraffic separately before deploying. The operations in Studio do not replace the plugin executable.

## 2. Understand the two regions

The active Studio region controls the route list, map and named Deploy button. XP installed region (on disk) reports the inspected plugin folder, not the live simulator's memory. At startup Studio inspects the standard ~/X-Plane 12/Resources/plugins/SeaTraffic path. After deployment or recovery it inspects that destination. Check the displayed folder, especially for test or nonstandard installations. An unregistered database may be labelled Unknown region. This read-only indicator never imports or overwrites the workspace.

## 3. Manage regions

Use **Regions → Regional manager…** (or **File → Open Workspace…**). Choose Name / register current to register or rename the current workspace. Choose Import saved region to register a compatible regional configuration folder, then select it and choose Open selected region. Switching saves the outgoing region and loads the selected one. Finish drawing and save edits first. Regions share ships.csv and fleet resources; switching does not switch the fleet. Route IDs are scoped to their database identity.

## 4. Find and extend routes

Select a route from the list or map; search by name or ID. Area overview is limited to geographically relevant displayed routes, not the total database. Use **Import / Export → Import TXT / KMZ / KML…** to add routes; use the Open command only when you intend to open a different route file. Use **Routes → Add shipping lanes (cargo / tanker / cruise)…** or **Routes → Draw a new route** for manual routes. **Routes → Build from OpenStreetMap…** adds to the active region by default; select Create a new saved region (instead of adding to active region) for a separate collection. Review data attribution and geometry before saving. Online map and OSM services have separate terms and availability limits.

## 5. Edit and simulate

Select a route and choose Edit waypoints. Drag ordinary waypoints or a segment to insert a point. Select a point to delete it; use Move protected point for deliberate endpoint or terminal movement. Undo and Redo support local editing. Original route displays the previous geometry for comparison; OSM / Satellite switches the map. Choose Save locally or Save & simulate. Check terminal references after geometry changes.

Use Terminal to configure a waypoint's dwell time, berth heading, alignment time and forward/starboard offsets. Use Settings for route operating settings and Assignments for vessel selection. Vessels → Vessel catalogue manages the shared fleet; Vessels → Import plugin vessel resources imports compatible resources. Choose vessels appropriate for the route and berth.

Simulate route opens the approximate runtime preview. Choose Vessel, Start at, Playback × (1–60), Loop and Follow. Use Play, Pause, Stop / reset and Step 1s. Check turns, approach, alignment, dwell and departure. This is not collision detection or an exact guarantee of X-Plane behaviour.

## 6. Save and deploy

Save locally, then use Deployment → Validate plugin configuration…. Resolve errors. Close X-Plane. Choose the named Deploy button and verify the intended region, route count, destination and currently installed region in the confirmation. Deploy only to the intended plugin folder. Studio backs up managed files and verifies the transaction. The plugin executable is not replaced. Restart X-Plane to load the configuration.

## 7. Recover an installation

Deployment → XP deployment history / Recovery… shows backups and their destinations. Select the appropriate backup and review the confirmation. Recovery affects the selected plugin folder only; the Studio region remains unchanged. The latest matching verified backup is required, and external modifications can block recovery. Older unverified backups are not automatically restorable. Keep operational backups in Studio's backups/ directory. A caught deployment failure is designed to roll back; abrupt power loss is not a tested recovery guarantee.

## 8. Keep your work safe

Back up the Studio source, workspace, regions, working lighting data and personal vessel resources separately from operational recovery backups. Personal preferences are stored under `~/.seatraffic_gui/` unless a custom settings location is configured. Git does not back up ignored working data. Do not publish personal data or unlicensed artwork. Close Studio before manually copying its working data. Do not run multiple instances against one workspace.

## 9. Lighting, smoke and visibility

Use **Vessels → Vessel Lighting Manager…** to work with family and individual lighting profiles, validate selections and enable or disable lighting. Keep original model files and working lighting configurations together. The lighting overlay is prepared during vessel deployment; the manager does not deploy changes by itself.

Use **Vessels → Vessel Funnel & Smoke Editor…** to configure smoke. **Vessels → Vessel assignment report…** lists explicit route assignments in saved regions, the active workspace or the visible area. A vessel without an explicit assignment may still be selected automatically.

Use **Deployment → Visibility and tracking settings…** to configure the simulator's operating coverage. The previously published default runtime coverage is 20 km rendering and 75 km tracking; choose appropriate settings for your simulator and performance. See Help → Collision avoidance and tracking (v3.4) for the current passing, speed adjustment and berth-occupancy behaviour.

## 10. Import and deploy vessels

1. Use **Vessels → Import new vessel models…**. Choose the intended vessel category and browse to the incoming OBJ8 model. The incoming vessels folder can be selected through the Vessels menu.
2. Confirm the display name and dimensions, and complete registration. Studio checks associated resources and prepares missing individual wakes. Inspect the final saved OBJ8 model and textures in the preview.
3. Verify that the registered vessel is enabled in the catalogue. Use the catalogue details to rename it rather than changing its OBJ filename or catalogue identifier.
4. Select a suitable route and use **Routes → Vessel assignments…** to assign the vessel. Save the route configuration. Registering a model alone does not create a route or assignment.
5. Validate the configuration, close X-Plane, and deploy to the intended SeaTraffic plugin folder. Choose **Deployment → Deploy vessel resources only…** for new or changed models, wakes, lighting and associated vessel resources. Use **Deployment → Deploy route configuration only…** for route and assignment changes. A full workspace deployment is also available; review its scope before confirming.
6. Check deployment history and restart X-Plane. Use the map symbol key in Help to identify the shared fourteen vessel categories.

User-provided new models can be organised in category and catalogue-ID folders under `workspace/ships/`; preserve inherited model paths and associated textures. The standard runtime can function independently with its legacy fleet. Different customised workspaces and deployments will naturally contain different vessels and routes.

If model conversion is needed, use the separately distributed XP Ship Studio converter, then inspect its final exported OBJ8 and textures before importing. No converter is required for a suitable existing OBJ8. Only import or redistribute material for which you have appropriate rights.

## 11. Scheduling

Select a route in Studio, choose Settings and set Operation to scheduled. Assign a suitable vessel using Assignments. Set Number of vessels and Departure interval (minutes). Continuous remains the default for legacy routes.

Enter both First departure and Last departure in UTC HH:MM, or leave both blank for unrestricted daily operation. Enter both seasonal dates in MM-DD format, or leave both blank for year-round operation. Departures are based on simulator UTC, not the computer clock. Existing journeys may finish after the departure window closes. Inactive scheduled vessels may be hidden.

For example, five vessels on a shuttle with a cycle of about 810 minutes and a 180-minute interval can depart at 10:00, 13:00, 16:00 and 19:00 UTC with a 10:00–21:30 departure window. A season of 04-01 to 09-30 restricts new departures. If too few vessels are available, the effective interval increases rather than increasing vessel speed. Check the Studio advisory, save, validate, close X-Plane, deploy and restart.

See the Edition 3 manual and the v3.4 collision-avoidance supplement for current automatic passing, speed adjustment and berth-occupancy handling. Calendar handling uses simulator day-of-year without a year.

## 12. Further help

The illustrated **Help → Complete User and Technical Manual** is available offline. Consult the [v3.4 collision-avoidance supplement](SeaTraffic-v3.4-Collision-Avoidance-Supplement.pdf), the [v3.5 vessel integration supplement](SeaTraffic-v3.5-Vessel-Integration-Supplement.pdf) and the [map symbol key](SeaTraffic-v3.5-Map-Symbols.png) for features added or refined after the main manual.

The optional SeaTraffic-compatible [Little Xpconnect 1.4.5-r1](https://github.com/kartingkid/SeaTraffic-XP12/releases/tag/connector-1.4.5-r1) enables SeaTraffic vessel information in Little Navmap. It is independently maintained and was tested with Little Navmap and Little Navconnect 3.2.5. The standard SeaTraffic runtime does not require this connector, and Studio does not install it.

For software and data terms, see [LICENSING.md](../LICENSING.md).
