# SeaTraffic Studio

Optional standalone configurator for SeaTraffic v3.0. Tested locally with Python 3.13.5 on Debian 13. Install Python with Tk support and dependencies using `python -m pip install -r requirements.txt`, then run `python seatraffic_gui.py`.

Use File → Import plugin workspace to initialise the local workspace from a compatible installation. Confirm the source and destination. Select a route on the map or list; use Routes menu to edit waypoints, terminals, assignments and operating settings. Save locally, simulate and validate. Close X-Plane before File → Deploy / Install. Use File → Deployment history / Restore for verified recovery. Restart X-Plane after deployment.

Studio is independent of the runtime; ordinary users do not need it. The workspace resides beside the application. Keep backups outside public source control. Public distribution and clean installation testing are pending. Intended software licence: LGPL 2.1, subject to inherited-source review.
