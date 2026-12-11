# Release NFO v1
**An open format for release information sheets. Your tag, your art, these facts.**

An NFO is the text file that ships with a release and tells a stranger what it is, how to check it and who
answers for it. No VCC branding or Discord membership is needed to use this format.

## Encoding: CP437 first
- **The `.nfo` file is CP437 bytes**, at most 80 columns. That is what classic NFO viewers read.
- **Any UTF-8 copy is a `.txt`** (for example `NAME.utf8.txt`). UTF-8 bytes are not CP437 bytes, and a viewer
  that expects one shows the other as garbage.
- No tabs, terminal escapes or meaning carried by colour alone.
- **A plain-language twin** (a README section or `-PLAIN.md`) gives the same facts with no art, including the
  limitations and how to verify.

## Required order
| Section | Holds |
|---|---|
| Masthead | Your name and art (optional wording) |
| RELEASE | Project, catalog, version, status, timestamp with zone, platform and architecture, licence, exact source commit |
| PURPOSE | Who it serves, what works, one real limitation |
| VERIFY | Each payload's filename, then its full SHA-256 on its own line; where the checksums live; signed or unsigned |
| INSTALL | Requirements; install, upgrade and removal; what stays behind |
| CLAIMS | Feature list with evidence, matching CLAIMS.md |
| SECURITY | The private reporting route; data, network and privilege disclosure |
| THANKS | Credits (with their OK) and upstream notices |
| Sign-off | Your crew's last line |

## Checksums
Ship `SHA256SUMS.txt` with one standard `hash  filename` line per payload. Never hash the checksum file inside
itself, or put an archive's hash inside that archive: publish those outside. Hash the files people actually
download. Version and replace; never overwrite. A source-only release says so and names its immutable commit.
A draft may say no artifact exists yet; a release may not contain placeholders.

## Starting points
- [`templates/TEMPLATE.nfo`](templates/TEMPLATE.nfo): blank, in CP437 bytes. [`TEMPLATE.utf8.txt`](templates/TEMPLATE.utf8.txt) is the same text in UTF-8.
- [NFO Forge](https://indicaindependent.github.io/nfo-forge/): make one in your browser.

---
<sub>Licence: [CC BY 4.0](LICENSE).</sub>
