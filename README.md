<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/banner-light.svg">
  <img src="docs/assets/banner-dark.svg" alt="VCC. Open source, open minds. Release-group craft, without the piracy. Ship it. Fix it. Ship it again." width="100%">
</picture>

<p align="center">
  <b>VCC is a release group for the open-source era.</b><br>
  Real tools, signed the way the old scene did it: a tag, a catalog number, an NFO and greets.<br>
  We keep the craft and leave the piracy behind.
</p>

<p align="center">
  <code>2 releases</code> &nbsp;.&nbsp; <a href="STANDARD.md"><code>The VCC Standard v1</code></a> &nbsp;.&nbsp; <a href="RELEASE-NFO-v1.md"><code>Release NFO v1</code></a> &nbsp;.&nbsp; <code>CC BY 4.0</code> &nbsp;.&nbsp; <code>VCC on discord</code>
</p>

## The releases

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/releases-light.svg">
  <img src="docs/assets/releases-dark.svg" alt="VCC-001 vcc-x402: Tip. Sign. Settle. Released v0.1.0 testnet on 2026-12-07, Apache-2.0, runs on Discord and Cloudflare Workers. VCC-002 Lanewire: Name it. Pair it. Hear it. 0.3.2 test build from 2026-12-11, Apache-2.0, Windows 10/11 and Linux." width="100%">
</picture>

**[VCC-001 . vcc-x402](https://github.com/indicaindependent/vcc-x402)**: pay-per-command micropayments for Discord.
One signature, USDC wallet to wallet. [Release v0.1.0](https://github.com/indicaindependent/vcc-x402/releases/tag/v0.1.0) (testnet).

**[VCC-002 . Lanewire](https://github.com/indicaindependent/vcc-lanewire)**: two-way lanes for your Base44 Superagent.
Test builds now; the public release is coming.

Every release lives in its own repository and is recorded on the **[Board](BOARD.md)**.

## Why a release group

The old release scene had real craft: a group name on every release, a numbered catalog, an NFO with hand-drawn
text art, greets at the bottom, and rivals who made each other better. It also ran on other people's software.
We keep the craft. Everything we release is ours to ship, in the open, under a licence anyone can read.

**Discord is our IRC.** The old groups formed, argued and announced in IRC channels; in 2026 that room is a
Discord server. The chat is where a group lives. The repository is where its releases live, and everything you
need to trust one (source, NFO, hashes, how to report a problem) is in public files you can read without an
account.

## The VCC Standard

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/promises-light.svg">
  <img src="docs/assets/promises-dark.svg" alt="The VCC Standard, ten promises: show the source; give people something to check; explain the build; tell the truth about the result; respect the machine; keep private things private; build for consenting users; make it readable and reportable; credit the work; own the second release." width="100%">
</picture>

Ten promises behind our tag, written so any group can adopt them under its own name. Read them in full,
with FIX, REPACK, PROPER and NUKE explained: **[STANDARD.md](STANDARD.md)**.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/trust-light.svg">
  <img src="docs/assets/trust-dark.svg" alt="How a release earns trust, in six steps: source, build, claims, NFO, checksums, board." width="100%">
</picture>

## The NFO

<img src="docs/assets/nfo-preview.png" alt="The VCC group info NFO: VCC block-letter masthead, OPEN SOURCE . OPEN MINDS, then the group, releases, standard, verify, start, security and greets sections, signed VCC // ship it again." width="100%">

<sub>[`VCC.nfo`](VCC.nfo), this group's info sheet, rendered from its CP437 bytes. Plain UTF-8 copy: [`VCC.utf8.txt`](VCC.utf8.txt).</sub>

Every VCC release ships one. **[Release NFO v1](RELEASE-NFO-v1.md)** is the open format: CP437 bytes in the
`.nfo`, a UTF-8 `.txt` copy, a plain-language twin, and a fixed order of sections from RELEASE to GREETS.

## Start your own group

Rivals are the fun part. Starting a group takes four things:

1. **A tag.** Yours, not ours.
2. **A catalog prefix** nobody on the Board uses.
3. **A home:** a server or a channel.
4. **One release that helps someone.**

Then send the Board a pull request ([CONTRIBUTING.md](CONTRIBUTING.md)). Compete on installs that work first
time, honest claims, clear NFOs and how fast you fix what breaks.

## Tools

<a href="https://indicaindependent.github.io/nfo-forge/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/indicaindependent/nfo-forge/main/docs/iim/iim-mini-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/indicaindependent/nfo-forge/main/docs/iim/iim-mini-light.png"><img src="https://raw.githubusercontent.com/indicaindependent/nfo-forge/main/docs/iim/iim-mini-dark.png" alt="NFO Forge" width="100%"></picture></a>

- **[NFO Forge](https://indicaindependent.github.io/nfo-forge/)**: make, show and fork your own `.nfo` in the
  browser. No build step, MIT. [Source](https://github.com/indicaindependent/nfo-forge).
- **[`templates/TEMPLATE.nfo`](templates/TEMPLATE.nfo)**: a blank Release NFO v1, in CP437 bytes.
- **[CHECKLIST.md](CHECKLIST.md)**: the release desk. Stop before posting if a box is empty.

## Find us

**VCC on discord**: release announcements go to `#releases`. See the [official club site](https://www.vibecodingclub.co/).

```
VCC // ship it again.
```

---

<sub>Text, templates and art: <a href="LICENSE">CC BY 4.0</a>. Each release carries its own licence. Not affiliated
with Discord or Base44; their names only say what our tools work with. Maintained by
<a href="https://github.com/indicaindependent">Indica Independent Media</a>.</sub>
