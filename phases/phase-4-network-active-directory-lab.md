# Phase 4 Network and Active Directory Concepts in a Lab

Study enterprise identity and network defence inside an isolated lab only. Plan 8 to 10 weeks at 10 hours each week. Work only in labs you own or training platforms that invite testing.

## Topics

1. Active Directory users, groups, policies, Kerberos and LDAP at concept level.
2. Network segmentation, jump hosts, firewall rules and privileged access tiers.
3. Windows event logs, Sysmon basics and central log collection in the lab.
4. Backup, patching and least privilege controls that stop common attack paths.

## Lab builds

1. Build 1 domain controller, 1 workstation and 1 log collector in isolation.
2. Create 3 privilege tiers and test which accounts can reach each tier.
3. Write detection notes for 10 Windows event types you generate safely.

## Gate

1. The lab domain never touches a real company network.
2. You can draw trust paths and admin paths from memory.
3. Each lab action has a matching log source and detection idea.

## Defender view

Watch domain controller logs, workstation logs and firewall logs in 1 timeline. Alert on new admin group members and unusual service creation.

## Free resources

[TryHackMe](https://tryhackme.com/) and [Hack The Box Academy](https://academy.hackthebox.com/) offer guided lab paths with legal targets.
