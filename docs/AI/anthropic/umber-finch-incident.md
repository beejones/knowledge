---
title: "The Umber Finch incident"
tags:
  - artificial-intelligence
  - anthropic
  - ai-security
  - incident-analysis
---

# The Umber Finch incident

**Incident period:** 15–27 December 2026 (Anthropic's stated test window)  
**Disclosed:** 25–27 December 2026  
**Product:** Claude Desktop  
**Status at 29 December 2026:** Anthropic says the test has been turned off; the component was removed from updated desktop releases.

## Executive summary

In late December 2026, independent developers reverse-engineering Claude Desktop discovered an encrypted component named `umber-finch.bin`. When enabled for selected accounts by Anthropic's servers, the component could inspect a wide range of attributes of the computer running Claude Desktop and return a device report. Anthropic acknowledged that it had run a limited anti-abuse test intended to identify account farms and people reselling access to Claude. An Anthropic engineer said the test did not read users' chats and had been switched off.

The controversy was not simply that a service used device information to prevent fraud. It was that a substantial device-inspection mechanism was bundled in the desktop app, encrypted and remotely activated, without a clear, contemporaneous explanation to affected users. This raised questions about transparency, consent, proportionality and the trust users place in AI applications installed on their own computers.

> **Important distinction:** researchers' offline analysis demonstrated what the module was capable of querying. It does not prove that every field in that test report was collected from real users. The exact data sent in production, the number of affected accounts and the complete retention/deletion outcome were not independently established in the public reporting available on 29 December 2026.

## What was Umber Finch?

`Umber Finch` was the internal name associated with an encrypted binary shipped inside Claude Desktop. Researchers reported that, after a user signed in, the client could contact an Anthropic endpoint. A server response supplied authorization material and a set of requested checks. If the account was selected for the test, the desktop client could unlock and execute the bundled module, inspect the host environment and submit a report.

This server-directed design matters: the app package contained the encrypted component, while the server could determine whether it was activated and which checks were requested. Users did not have a clearly presented, per-user setting to approve or decline this particular test.

![Conceptual flow of the Umber Finch device check](images/umber-finch-flow.svg)

*Conceptual illustration based on public reverse-engineering reports; it is not a packet capture or a reproduction of Anthropic's internal architecture.*

## What information could it inspect?

The reverse-engineering report described queries in several broad categories:

- **Device and hardware:** processor, memory, graphics hardware, storage, motherboard, firmware and persistent machine identifiers.
- **Security posture:** TPM-related information, Secure Boot, disk encryption, Windows Defender and other security software.
- **Network environment:** network interfaces, IP configuration, DNS, proxy settings, listening ports and selected host-file or certificate details.
- **Operating environment:** operating-system version, locale, language, time zone, usernames, session and privilege information.
- **Virtualisation and integrity signals:** virtual-machine or cloud-host indicators, debugging and instrumentation tools, and signs of application modification.
- **Limited interaction counters:** a short-window count of keyboard and mouse events was reported. Researchers said they found no evidence that the component captured the actual characters typed, mouse coordinates or chat contents.

The LiteLoaderCC analysis reported that an offline test harness made 153 native system queries and produced a 136-field report. These numbers describe the module's demonstrated capability in that test harness—not proof that Anthropic received 136 fields from every affected user. A separate captured live exchange reportedly showed a smaller requested set, with part of the returned payload encrypted.

![Categories of device information examined](images/umber-finch-data-categories.svg)

## Why did Anthropic do it?

Anthropic staff member Addy Osmani said on 27 December that the test was intended to catch account farms and people reselling access to Claude, which violate the company's policies. Device signals can help a service detect patterns such as many accounts being operated from the same machine, virtualised environments or suspicious network configurations.

That is a legitimate anti-abuse objective. The debate concerns whether the scope and method were proportionate, whether users were adequately informed, and whether such checks should be opt-in, narrowly scoped or independently auditable. A fraud-prevention goal does not by itself settle those questions.

## Timeline

- **15 December 2026:** beginning of the test window later described by Anthropic.
- **25–26 December:** independent developers published technical findings after examining Claude Desktop and its network behaviour.
- **27 December:** Addy Osmani publicly described the feature as a test against account farms and resellers, said it did not read chats, and stated that it had been turned off.
- **28 December:** reporting said updated Claude Desktop releases no longer included the Umber Finch component.
- **29 December:** the public discussion continued, with questions remaining about the exact production data collected, the number of accounts involved and independent verification of deletion.

![Umber Finch incident timeline](images/umber-finch-timeline.svg)

## What is confirmed, and what remains uncertain?

| Point | Assessment as of 29 December 2026 |
|---|---|
| An encrypted device-inspection component was present in Claude Desktop | Confirmed by independent reverse engineering and Anthropic's acknowledgement of a test. |
| Its stated purpose was to detect account farms and resellers | Confirmed as Anthropic's explanation. |
| It could inspect many hardware, security, network and environment attributes | Demonstrated in researchers' analysis. |
| Every one of the 136 reported fields was sent by real users | **Not established.** The 136-field result came from an offline test harness. |
| It read chats or recorded the actual contents of keystrokes | Anthropic said it did not read chats; researchers reported no evidence of keystroke-content capture. |
| Fewer than 10% of consumer accounts were included | Reported by Anthropic in coverage, but not independently auditable from public evidence. |
| All collected data has been deleted | Anthropic said it would delete the data; public reporting did not provide independent verification of complete deletion. |

## Why it became a privacy incident

The key issue was the gap between the user's expectation and the application's behaviour. People install Claude Desktop to interact with an AI assistant, often granting it access to files, development environments or other local resources. A hidden, remotely activated device-inspection component expands that trust boundary. Even if its goal is anti-fraud, users reasonably expect meaningful notice about what is inspected and why.

The incident illustrates several principles for desktop AI software:

1. **Transparency:** explain device checks before they run, in language users can understand.
2. **Data minimisation:** collect only the signals needed for a clearly defined anti-abuse purpose.
3. **Proportionality:** avoid turning a narrow account-integrity check into broad endpoint reconnaissance.
4. **User control:** provide appropriate controls and explain when organisational policy or legal requirements limit them.
5. **Auditability:** make the scope, retention and deletion practices verifiable by independent reviewers.
6. **Separation of concerns:** distinguish ordinary product telemetry, anti-fraud checks, crash reporting and model-request metadata.

## What should Claude Desktop users do?

- Update Claude Desktop to a release published after the removal of the component. Contemporary reporting identified Windows release **20.3155.2** and macOS release **19.39161.8** as builds without the Umber Finch payload; verify the current version and update channel in the app rather than relying solely on these historical version numbers.
- If you use Claude in a managed or sensitive environment, review your organisation's policies for desktop AI applications and endpoint data collection.
- Remember that removing this particular component does not imply that an application collects no telemetry at all. Review the current privacy documentation and product settings for the telemetry categories that remain.

The incident does not establish that Claude Desktop was reading documents, passwords or chat contents through Umber Finch. It does demonstrate why users and administrators should scrutinise the permissions, local inspection and telemetry behaviour of any AI desktop application.

## Sources and further reading

- [BleepingComputer — Anthropic removes Claude app system scanner after backlash (28 December 2026)](https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/)
- [The Indian Express — What is Anthropic's Umber Finch experiment? (29 December 2026)](https://indianexpress.com/article/technology/artificial-intelligence/what-is-anthropic-umber-finch-experiment-claude-user-privacy-11025282/)
- [LiteLoaderCC technical report — Umber Finch device-check analysis](https://github.com/LiteLoaderCC/LiteLoaderCC)
- [The Verge — Anthropic removes Claude feature that silently scanned your devices (29 December 2026)](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner)

*This page is a historical technical summary based on information publicly available on 29 December 2026. Details may change as Anthropic publishes further clarification or independent analysis becomes available.*
