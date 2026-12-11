# The VCC Standard
**v1 . 2026-12-11 . OPEN SOURCE . OPEN MINDS**

A good release tells a stranger three things: what they are getting, how to check it, and who will put it right.
These ten promises are how we answer. Take them, put your own name on them, and ship under your own brand.

## Ten promises

1. **Show the source.** Link the exact released tag and commit. Ship the licence and keep upstream notices.
   Apache-2.0 is VCC's default; any OSI-approved licence works.
2. **Give people something they can check.** Name every payload with its filename, size and full SHA-256.
   State signing separately: a matching hash does not make an unknown publisher trustworthy.
3. **Explain the build.** Record the toolchain, pinned dependencies, commands and test platform. Call a build
   reproducible only after an independent rebuild matches its bytes.
4. **Tell the truth about the result.** CLAIMS.md separates shipped, tested, planned and unsupported, with
   evidence for every shipped claim. A screenshot is not an installation test.
5. **Respect the machine.** No hidden telemetry. Disclose network destinations, data sent, privileges, local
   storage and what uninstalling leaves behind.
6. **Keep private things private.** Scan the source, the payloads and the notes. No credentials, private
   infrastructure or personal data in a release. Say which keys are public and where private keys live.
7. **Build for consenting users.** No stolen software, malware, or tools meant to act on people or systems
   without their consent. Document the intended use and real limitations.
8. **Make it readable and reportable.** Ship a plain-text twin of the NFO. SECURITY.md names a private
   reporting route that works, and the supported versions. Test the route before you list it.
9. **Credit the work.** Thank the people and projects who helped, and ask before naming anyone. A thank-you
   is not a licence, and not an endorsement.
10. **Own the second release.** Keep a dated correction trail. Tell users what changed, what to stop using and
    what to download instead. Never swap a binary under an old hash or quietly move a tag.

## What gets a number
A catalog number belongs to a **project**, not to a build. VCC-001 stays VCC-001 across every version. A crew
owns its prefix and never reuses a number. A fork credits the release it came from and uses its own tag.

| Word | Means |
|---|---|
| **HOTFIX** | A code change, with a new version. |
| **REBUILD** | The same source with a packaging fix, and a new artifact identity. |
| **CORRECTION** | A tested replacement for one specific broken release. Link both ways. |
| **WITHDRAWN** | We pulled our own release. Never a verdict on someone else's. Keep the notice and the hashes. |

A typo needs a dated edit, not a withdrawal.

## From workbench to Board
1. The maker freezes a candidate.
2. A reviewer checks a fresh download, the claims, accessibility and the install path. If one person did both
   jobs, say so.
3. The crew's release owner decides whether to ship.
4. Source, payloads, NFO and checksums are published together. Then the Board entry, then the announcement.

If a check fails, the entry stays reserved, not released.

## Changing this standard
By a reviewed change with a reason and a version number. A breaking change gets a new major version. Every
release keeps the rules it shipped under, and nothing gets a retroactive badge.

---
<sub>Licence: [CC BY 4.0](LICENSE). Copy it, adapt it, credit "VCC".</sub>
