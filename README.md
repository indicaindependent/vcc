<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/banner-light.svg">
  <img src="docs/assets/banner-dark.svg" alt="VCC. Open source, open minds. Vibe coding is the new release scene. Ship it. Fix it. Ship it again." width="100%">
</picture>

<p align="center">
  <b>Vibe coding is the new release scene.</b><br>
  Anyone can build real software now, so put your name on it.<br>
  VCC ships tools under one tag, with a catalog number and an NFO.
</p>

<p align="center">
  <code>3 releases</code> &nbsp;.&nbsp; <a href="STANDARD.md"><code>The VCC Standard v1</code></a> &nbsp;.&nbsp; <a href="RELEASE-NFO-v1.md"><code>Release NFO v1</code></a> &nbsp;.&nbsp; <code>CC BY 4.0</code> &nbsp;.&nbsp; <code>VCC on discord</code>
</p>

## The releases

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/releases-light.svg">
  <img src="docs/assets/releases-dark.svg" alt="VCC-001 vcc-x402: Tip. Sign. Settle. Released v0.1.0 testnet on 2026-12-07, Apache-2.0. VCC-002 Lanewire: Name it. Pair it. Hear it. Released 0.3.3 on 2026-12-12, Apache-2.0, Windows 10/11 and Linux. VCC-003 VCC Badges: Earn it. Show it. Released 2.0.0 on 2026-12-14, MIT, browser and Python 3. VCC-004 Pin 0: Six chambers. One front door. Released 1.1.2 on 2026-12-22, Apache-2.0." width="100%">
</picture>

**[VCC-001 . vcc-x402](https://github.com/indicaindependent/vcc-x402)**: pay-per-command micropayments for Discord.
One signature, USDC wallet to wallet. [Release v0.1.0](https://github.com/indicaindependent/vcc-x402/releases/tag/v0.1.0) (testnet).

**[VCC-002 . Lanewire](https://github.com/indicaindependent/vcc-lanewire)**: two-way lanes for your Base44 Superagent.
Signed, labelled, no copy-paste after setup. [Release 0.3.3](https://github.com/indicaindependent/vcc-lanewire/releases/tag/v0.3.3) (Windows).

**[VCC-003 . VCC Badges](https://github.com/indicaindependent/vcc-base44-badges)**: your Base44 badges on your GitHub profile.
Paste your profile link, get a card. [Make yours in the browser](https://indicaindependent.github.io/vcc-base44-badges/) . [Release 2.0.0](https://github.com/indicaindependent/vcc-base44-badges/releases/tag/v2.0.0).

**[VCC-004 . Pin 0](https://github.com/indicaindependent/vcc-pin0)**: a private AI assistant with six expert chambers, on your own machine.
Runs on Linux with one GPU; risky requests are held, never run; swap the six chambers from packs. [Release 1.1.2](https://github.com/indicaindependent/vcc-pin0/releases/tag/v1.1.2). Pin 0 continues as an IIM release: [1.5.3](https://github.com/indicaindependent/pin0/releases/tag/v1.5.3).

Every release lives in its own repository and gets a row on the **[Board](BOARD.md)**.

## Why put a name on it

Vibe coding put real software in everyone's hands. What usually goes missing is the release: a name people
recognise, a number that tracks it, and one file that says what it is, how to check it and who fixes it when it
breaks. VCC does that in public, with tools we built and have the right to ship, under licences anyone can read.

Release groups of old met up on IRC. **Our home is the VCC discord.** The chat is where a crew hangs out; the
repository is where its releases live, and everything you need to trust one (source, NFO, hashes, how to report
a problem) is in public files you can read without an account.

## The VCC Standard

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/promises-light.svg">
  <img src="docs/assets/promises-dark.svg" alt="The VCC Standard, ten promises: show the source; give people something to check; explain the build; tell the truth about the result; respect the machine; keep private things private; build for consenting users; make it readable and reportable; credit the work; own the second release." width="100%">
</picture>

Ten promises behind a tag, written so any crew can adopt them under its own name. The full text, plus what
HOTFIX, REBUILD, CORRECTION and WITHDRAWN mean: **[STANDARD.md](STANDARD.md)**.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/trust-light.svg">
  <img src="docs/assets/trust-dark.svg" alt="How a release earns trust, in six steps: source, build, claims, NFO, checksums, board." width="100%">
</picture>

## The NFO

<img src="docs/assets/nfo-preview.png" alt="The VCC info NFO: VCC block-letter masthead, OPEN SOURCE . OPEN MINDS, then the who, releases, standard, verify, security and thanks sections, signed VCC // ship it again." width="100%">

<sub>[`VCC.nfo`](VCC.nfo), our info sheet, rendered from its CP437 bytes. Plain UTF-8 copy: [`VCC.utf8.txt`](VCC.utf8.txt).</sub>

Every VCC release ships one: a text file with a block-letter logo that tells a stranger what they're getting.
**[Release NFO v1](RELEASE-NFO-v1.md)** is the open format: CP437 bytes in the `.nfo`, a UTF-8 `.txt` copy, a
plain-language twin, and a fixed order of sections from RELEASE to THANKS.

## Tools

<a href="https://indicaindependent.github.io/nfo-forge/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/indicaindependent/nfo-forge/main/docs/iim/iim-mini-dark.png"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/indicaindependent/nfo-forge/main/docs/iim/iim-mini-light.png"><img src="https://raw.githubusercontent.com/indicaindependent/nfo-forge/main/docs/iim/iim-mini-dark.png" alt="NFO Forge" width="100%"></picture></a>

- **[NFO Forge](https://indicaindependent.github.io/nfo-forge/)**: make, preview and fork your own `.nfo` in the
  browser. No build step, MIT. [Source](https://github.com/indicaindependent/nfo-forge).
- **[`templates/TEMPLATE.nfo`](templates/TEMPLATE.nfo)**: a blank Release NFO v1, in CP437 bytes.
- **[CHECKLIST.md](CHECKLIST.md)**: the release checklist. Don't post until every box is ticked.

## Cohorts

- **[cohorts-public](https://github.com/vcc-cohorts/cohorts-public)**: each cohort project, private in full and public as a sanitized snapshot.
- **[VibeMaestro](https://github.com/indicaindependent/vcc-vibemaestro-multi-agent-orchestrator)**: the builder's companion agent for VCC cohorts.

## Find us

**VCC on discord**: release announcements go to `#releases`. See the [official club site](https://www.vibecodingclub.co/).

```
VCC // ship it again.
```

---

<sub>Text, templates and art: <a href="LICENSE">CC BY 4.0</a>. Each release carries its own licence. Not affiliated
with Discord or Base44; their names only say what our tools work with. Maintained by
<a href="https://github.com/indicaindependent">Indica Independent Media</a>.</sub>
