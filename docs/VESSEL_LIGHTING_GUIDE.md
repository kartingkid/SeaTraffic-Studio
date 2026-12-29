# SeaTraffic Studio — Vessel Lighting Guide

## 1. Start with families
Open Vessels > Vessel Lighting Manager. The opening table shows all registered families, member counts, saved defaults and enabled counts. Double-click a family to see its members. Unclassified lists models that could not be matched, including missing or invalid assets.

## 2. Configure family defaults
Select a member as the visual reference. Choose Edit family navigation. Position the lights and use Save family defaults. The current native builder requires port, starboard, forward and aft masthead and stern positions. All-round white is optional; leave it unset unless appropriate. This is simulator configuration, not certification of maritime compliance.
Choose Edit family illumination. Paint the windows and use File > Save family mask. The family editor loads the family mask, not the selected vessel's override. Both defaults are shared by compatible members.

## 3. Individual exceptions
The member table distinguishes Family, Individual and Not set for navigation and illumination. Existing individual overrides take precedence. Select a member and use Vessel navigation or Vessel illumination to edit its override. Use family navigation or Use family illumination archives only that override. No other override is removed.

## 4. Validate and enable
Validate family checks each member and tests the native asset builder. Warnings require review; errors block enabling. Enable family validates all members before saving enablement; if any fail, no new enablement changes are saved. Enable vessel applies only to the selected model. Disable changes the desired next deployment, not the installed assets. Fleet operations are available on the family overview. Validation results are session-local and cleared after editor changes; saved configuration and enablement persist.

## 5. Deployment
Close the manager and X-Plane. Use Deployment > Deploy vessel resources only. Studio builds derived OBJ and LIT assets and uses its existing backup and recovery mechanism. Routes and the plugin binary are unchanged. To compare actual installed assets, reopen the manager and choose Check installed assets, then select the plugin folder. Matches means model and relevant textures match the desired assets, not that visual testing has passed. Pending means different; Not checked means no destination selected. Comparison may take time.

## 6. New families
Import vessel resources through Studio first. Open Unclassified and select a valid model, then Create family from selected vessel. Studio assigns an unused ID and groups models with identical geometry fingerprints. Rename family changes the display name, not identity. Incompatible geometry is not forced into a family. Family deletion is not offered in this version.

## 7. Future lighting
The profile format reserves external_lights and operational_lights for future development. Floodlights, towing/fishing combinations, smaller-vessel navigation rules and condition-dependent lights are not implemented by this update. Do not enable unsuitable configurations simply to satisfy the current five-light validator.
