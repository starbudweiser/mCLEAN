# mCLEAN: user guide

Version 1.4.4. mCLEAN shows your Mac's memory in the menu bar and frees it in one click. It needs macOS 14 or later.

## Install

1. Download the zip of the [latest release](https://github.com/starbudweiser/mCLEAN/releases/latest).
2. Unzip it and move `mCLEAN.app` to your Applications folder.
3. Open the app. A ring appears in the menu bar, with no Dock icon.

The ring shows the share of memory used and turns orange or red when memory pressure rises. Click it to open the panel. Right-click it for the menu: Settings, Check for Updates, About, Quit.

## The panel

<img src="img/panel-en.png" width="320" alt="mCLEAN panel">

- Available memory, then the breakdown: processes, wired, compressed, file cache, free.
- Memory pressure, swap and a history of memory used.
- The four biggest apps and the other processes (approximate).
- Inactive apps, with a Quit button. Quit sends a normal quit request, so the app can offer to save.
- The gear at the top right opens the settings.

## Cleaning

**Clean** asks for no password. mCLEAN allocates memory in 0.5 GB steps, which pushes the file cache out of RAM, then releases it. A run lasts 20 seconds at most. It stops earlier if pressure, swap or compression rise, or if only the 2 GB reserve is left. Cancel interrupts it. The gain in free memory is shown afterwards.

**Deep** asks for your administrator password, runs `purge`, then a stronger pass (40 seconds at most) that also targets a quarter of the app memory. If you decline the password, nothing runs.

macOS can already reclaim the file cache on demand: cleaning makes it free right away and does not add memory to your Mac.

## Automatic clean

It is off by default. It runs a simple clean when available memory falls below the threshold (8 GB by default), with a minimum time between two runs (30 minutes by default). It does not run under high pressure, within 10 minutes of a safeguard alert, or when the Mac has been idle for more than 20 minutes.

## Safeguard

On by default, it watches memory and CPU.

- Critical memory: alert with a Quit button.
- An app growing by 3 GB in 30 seconds while memory is already tight: alert.
- A background process holding the CPU for 30 seconds on a saturated Mac: priority lowered until that process ends.
- An AI or render job when the memory margin runs out (one eighth of the memory, 6 GB at least): paused. This covers known tools (Python, MLX, Ollama, Blender, ffmpeg and others) from 1.5 GB, and any process without a window from 4 GB. It resumes when memory is back at 125% of the margin, after 90 seconds at the latest, or when mCLEAN quits.
- Quitting inactive apps in an emergency: an option, off by default.

The frontmost app is never slowed down or paused. Decisions are written to `~/Library/Logs/mCLEAN/journal.log`.

## Settings

| Tab | Contents |
| --- | --- |
| General | Open at login, menu bar (icon, text or both), percentage, Deep button, theme, refresh interval (1 to 30 s) |
| Automatic | Automatic clean, threshold, delay, end notification, safeguard |
| Inactive apps | Display, notifications (apps of 200 MB or more), delay (3 h by default), ignored apps |
| Updates | Automatic install, installed version, check |

<img src="img/settings-auto-en.png" width="440" alt="Automatic tab">

## Updates

With "Install automatically" (on by default), mCLEAN checks the latest version published on GitHub once a day, verifies the package and its signature, replaces the app and relaunches it, never during a clean. If you turn this setting off, the automatic check stops too: use "Check now".

## Help

The app follows your Mac's language: English, French, Spanish or Italian, with English otherwise. If notifications do not arrive, allow mCLEAN in System Settings, Notifications. To report a problem: [GitHub Issues](https://github.com/starbudweiser/mCLEAN/issues).

mCLEAN is released under the MIT license, as is and without warranty. It is inspired by AppYogi's Memory Cleaner and is not affiliated with its authors.
