# Logistics — Supply Chain 360

This private repository contains the Supply Chain 360 project snapshot from Dropbox.

## Download the full project

Download and extract the complete 74-file folder snapshot from the [v1.0.0 release](https://github.com/pri-mej001/logistics/releases/download/v1.0.0/logistics-dropbox-2026-12-03.zip). It includes the Power BI report, notebooks, source and cleaned datasets, exports, requirements, definitions, and project brief.

The Power BI report in the archive is `SupplyChain360.pbix`.

## Updating the Power BI report

Power BI Desktop does not push each edit to GitHub automatically. To keep editable report definitions in version control:

1. Open `SupplyChain360.pbix` in Power BI Desktop.
2. Use **File → Save As → Power BI Project (.pbip)** and save the project in a local clone of this repository. PBIP stores report and semantic-model definitions as files.
3. After editing and saving in Power BI, use GitHub Desktop (or another Git client) to review, commit, and push the changed project files.

A Fabric workspace can also connect supported Power BI items to GitHub. That requires an eligible Fabric/Premium/PPU workspace, the tenant Git settings, and a GitHub connection; changes are committed from the workspace source-control panel. This is a manual commit/push step, not an automatic push on every save.

## Data handling

The archive includes customer and order datasets. Keep this repository private and review its collaborator access before sharing it.
