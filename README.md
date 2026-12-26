# Playlet for Roku TV (modified version)

A YouTube app for Roku TVs, with a new look and extra features.

This is a **changed copy of [Playlet](https://github.com/iBicha/playlet)** by iBicha and contributors, who made the original app. It is not the official Playlet, and it is not connected to YouTube, Google or Roku. Please report problems with this version here, not to the original makers.

## Download

**[Download Playlet-TV.zip](https://github.com/ManiArukrish/Playlet-Roku-TV/raw/main/Playlet-TV.zip)** and do not unzip it.

## Install it on your Roku TV

**New to this? Follow the [step-by-step guide](INSTALL-GUIDE.md).** It covers every step, how to use the app, and what to do if something goes wrong. The short version is below.

You need a Roku TV or Roku stick, and a computer on the same Wi-Fi.

**1. Turn on developer mode on the TV**
1. On the Roku remote press: **Home** 3 times, **Up** 2 times, then **Right, Left, Right, Left, Right**.
2. A Developer Settings screen opens. Write down the web address it shows, such as `http://192.168.x.x`.
3. Choose **Enable installer and restart**, accept the agreement, and make up a password.

**2. Install from the computer**
1. Open that web address in a browser on the computer.
2. Sign in with the user name `rokudev` and the password you made.
3. Click **Upload**, choose `Playlet-TV.zip`, then click **Install**.

The app opens on the TV, and its tile is at the end of the Roku home screen.

A Roku keeps only one app installed this way. Installing this one replaces any other.

## What is different from the original

- Red and black look, with a layout closer to YouTube
- Home page with many rows, and a Refresh button
- Video Glimpse: rest on a video in Home and a short silent preview plays (can be turned off in Settings)
- Back puts the playing video in the corner, and it keeps playing
- Plays videos in their original language instead of a dubbed voice (can be turned off in Settings)
- Channel page with videos by date and by section, opened from the player
- Suggested videos near the end of a video, without autoplay
- Buttons for subtitles, picture quality, sleep timer and sound only
- Shows Tamil, Malayalam, Hindi, Telugu, Kannada and more scripts, and emoji
- Best picture quality by default
- Subscriptions page and an improved search page

Changes made in December 2026. The code comes from Playlet v0.48.12.

## For developers

All the source code is in this project. Run `npm install`, then see the original project's guide in [ORIGINAL-README.md](ORIGINAL-README.md). Privacy information from the original app is in [PRIVACY.md](PRIVACY.md).

## Licence

[GNU AGPL v3](LICENSE), the same as the original Playlet. You may use, share and change it, as long as you share the source code under the same licence. The added fonts have their own licences in `playlet-lib/src/fonts`.
