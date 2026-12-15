# Home Lab Guide

## Tier 1 laptop with 8GB RAM

Run 2 virtual machines with 2GB RAM each and keep the host system light. Use snapshots before each exercise and delete old snapshots each month. Store lab files on 1 encrypted folder with dated names.

## Tier 2 laptop or desktop with 16GB RAM

Run 4 virtual machines for attacker, web target, Windows workstation and log collector roles. Give the log collector 4GB RAM so searches stay fast. Keep 100GB free disk for snapshots and packet captures.

## Tier 3 small server or cloud test account

Run 6 or more machines only after Tier 2 gates pass. Set budget alerts, tags and delete dates on every cloud resource. Shut the lab down outside study hours to control cost.

## Network rules

1. Lab machines use host only or isolated virtual networks.
2. Lab machines never bridge to home WiFi or work networks.
3. Internet access stays off for target machines unless a guide needs updates.
4. Snapshots get taken before changes and after clean setup.
