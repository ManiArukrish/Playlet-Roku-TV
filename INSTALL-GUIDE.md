# Step-by-step guide

Follow the steps in order. It takes about 15 minutes, and you only need to do parts 1 to 4 once.

- [Before you start](#before-you-start)
- [Part 1: Download the app file](#part-1-download-the-app-file)
- [Part 2: Turn on developer mode on the TV](#part-2-turn-on-developer-mode-on-the-tv)
- [Part 3: Open the installer page on your computer](#part-3-open-the-installer-page-on-your-computer)
- [Part 4: Install the app](#part-4-install-the-app)
- [Part 5: Use the app](#part-5-use-the-app)
- [Update to a newer version](#update-to-a-newer-version)
- [If something goes wrong](#if-something-goes-wrong)
- [Remove the app](#remove-the-app)

## Before you start

You need:

- A **Roku TV** or a **Roku stick/box**. It does not work on Samsung, LG, Android or Fire TVs.
- The Roku remote.
- A computer (Windows or Mac).
- The TV and the computer on the **same Wi-Fi**.

A Roku keeps only one app installed this way. If you already have one, this app replaces it.

## Part 1: Download the app file

1. On the computer, click this link: **[Download Playlet-TV.zip](https://github.com/ManiArukrish/Playlet-Roku-TV/raw/main/Playlet-TV.zip)**
2. The file goes to your **Downloads** folder.
3. **Do not open or unzip it.** The TV needs the zip file as it is.

> On a Mac, Safari may unzip it by itself. If you get a folder instead of a zip file, download it again with Chrome or Firefox.

## Part 2: Turn on developer mode on the TV

1. Turn on the TV and go to the Roku home screen.
2. On the remote, press these buttons one after another, without long pauses:

   | Press | How many times |
   |---|---|
   | **Home** | 3 |
   | **Up** | 2 |
   | **Right** | 1 |
   | **Left** | 1 |
   | **Right** | 1 |
   | **Left** | 1 |
   | **Right** | 1 |

3. A screen called **Developer Settings** opens. If it does not, start again from Home.
4. The screen shows a web address, like `http://192.168.1.25`. **Write it down.** Yours will have different numbers.
5. Choose **Enable installer and restart**.
6. Read the agreement and accept it if you agree.
7. Make up a password and **write it down**. You need it in Part 3.
8. The TV restarts. Wait until the home screen is back.

## Part 3: Open the installer page on your computer

1. Open Chrome, Edge, Firefox or Safari.
2. Click the address bar at the top and type the address from Part 2, for example `http://192.168.1.25`. Then press **Enter**.
3. The browser may say **Not secure**. That is normal here: the page comes from your own TV, not from the internet.
4. A sign-in box opens. Fill in:
   - User name: `rokudev`
   - Password: the one you made in Part 2
5. A page called **Development Application Installer** opens.

## Part 4: Install the app

1. Click **Upload**.
2. Choose `Playlet-TV.zip` from your **Downloads** folder.
3. Click **Install**. If another app was there before, the button may say **Replace**.
4. Wait until the page says the install succeeded.
5. The app opens on the TV by itself.

Next time, open it from the Roku home screen. Its tile is **at the end of the list**, after your other apps.

You can now close the page on the computer. The app works without the computer.

## Part 5: Use the app

You can watch without signing in. To see your own subscriptions, open **Profile** in the menu on the left and follow the steps on the screen.

| What you want | What to press |
|---|---|
| Play a video | Move to it and press **OK** |
| See a short preview (Video Glimpse) | Stay on a video in Home for about 2 seconds |
| Pause or play | **Play/Pause** |
| Show the player buttons | **Up** or **Down** while a video plays |
| Make the video small and keep it playing | **Back**. If the player buttons are showing, press **Back** twice |
| Make the small video full screen again | The **star (\*)** button |
| Close the small video | On Home, press **Back** until you are in the left menu, then **Back** once more |
| Turn on subtitles | Show the player buttons, choose **CC**, then a language |
| Get new videos on Home | Go to the bottom of Home and choose **Refresh** |

Two useful switches are in **Settings**, then **Playback**:

- **Video Glimpse**: turns the short previews on or off.
- **Original language only**: when on, videos play in the language they were made in. Turn it off to choose dubbed voices.

## Update to a newer version

1. Download `Playlet-TV.zip` again (Part 1). Delete the old file first, so you do not mix them up.
2. Open the installer page and sign in (Part 3).
3. Upload the new file and click **Install** or **Replace** (Part 4).

You do not need to repeat Part 2.

## If something goes wrong

**The Developer Settings screen does not open**
Press the buttons a little faster and count them carefully. Start again with Home 3 times.

**The web address does not open on the computer**
- Check that the TV is on, and that the TV and computer use the same Wi-Fi. A guest Wi-Fi often does not work.
- Type `http://` at the start, not `https://`.
- The numbers can change. To see them again, on the TV open **Settings**, **Network**, **About**, and look for **IP address**.
- Turn off any VPN on the computer.

**It does not accept the password**
- The user name is always `rokudev`, in small letters.
- Forgot the password? Do Part 2 again to open Developer Settings, and set a new one there.

**The install fails**
- Make sure you chose the zip file, and not a folder.
- Download the file again. It should be about 4 MB.

**I cannot find the app on the TV**
Go to the very end of the app list on the Roku home screen.

**A video does not play**
- Try another video. Some videos are blocked by their owner or by country.
- Close the app and open it again.
- Restart the TV: **Settings**, **System**, **Power** (on some models **System restart**).

**Home feels slow**
Turn off **Video Glimpse** in **Settings**, then **Playback**.

**It still does not work**
Write what you see, and your Roku model, in the [Issues page](https://github.com/ManiArukrish/Playlet-Roku-TV/issues). Do not post your password there.

## Remove the app

1. On the Roku home screen, move to the app's tile.
2. Press the **star (\*)** button and choose **Remove app** (or **Remove channel**).

To turn developer mode off as well, press the same buttons as in Part 2 and choose **Disable installer**. This also removes the app.
