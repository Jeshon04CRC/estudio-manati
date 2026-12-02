# Hosting guide: how to publish an online study like this one

Step-by-step instructions to build, test and publish a static online study (a single `index.html` plus a `config.js` and some videos) on a free web page, and to collect the participants' answers without running your own server.

This is the exact setup used by the manatee motion-perception study. You can follow it to republish this study, or to adapt the same structure to a different one.

---

## Contents

1. [What you will end up with](#1-what-you-will-end-up-with)
2. [What you need](#2-what-you-need)
3. [Step 1: Prepare the videos](#step-1-prepare-the-videos)
4. [Step 2: Set up DataPipe (where the answers are saved)](#step-2-set-up-datapipe-where-the-answers-are-saved)
5. [Step 3: Edit `config.js`](#step-3-edit-configjs)
6. [Step 4: Test it on your computer](#step-4-test-it-on-your-computer)
7. [Step 5: Put the files on GitHub](#step-5-put-the-files-on-github)
8. [Step 6: Turn on GitHub Pages](#step-6-turn-on-github-pages)
9. [Step 7: Test the live site](#step-7-test-the-live-site)
10. [Step 8: Pre-launch checklist](#step-8-pre-launch-checklist)
11. [Step 9: Share the link with participants](#step-9-share-the-link-with-participants)
12. [Updating the site after it is live](#updating-the-site-after-it-is-live)
13. [Collecting and merging the data](#collecting-and-merging-the-data)
14. [Troubleshooting](#troubleshooting)
15. [Adapting this to a different study](#adapting-this-to-a-different-study)

---

## 1. What you will end up with

A public web address, for example `https://<your-username>.github.io/<repository-name>/`, that anyone can open in a browser. Everything runs in the participant's browser. There is no server to maintain.

```mermaid
flowchart LR
    U[Participant's browser] -- downloads page and videos --> GH[GitHub Pages<br/>free hosting]
    U -- sends one CSV at the end --> DP[DataPipe<br/>pipe.jspsych.org]
    DP -- saves the file --> GD[Your Google Drive]
```

| Piece | What it does | Cost |
|---|---|---|
| GitHub Pages | Serves `index.html`, `config.js` and the videos | Free (public repository) |
| DataPipe | Receives each participant's answers and writes them to your storage | Free |
| Google Drive | Stores one CSV file per participant | Free (15 GB shared with Gmail and Photos) |

---

## 2. What you need

**Accounts (all free)**

- A **GitHub** account: <https://github.com/signup>
- A **Google** account (for Drive)
- A **DataPipe** account: <https://pipe.jspsych.org> (use **Sign Up** in the header)

**Software on your computer**

| Tool | Used for | Required? |
|---|---|---|
| A modern browser (Chrome, Edge, Firefox) | Testing | Yes |
| A text editor, for example [VS Code](https://code.visualstudio.com/) | Editing `config.js` | Yes |
| [Git](https://git-scm.com/downloads) or [GitHub Desktop](https://desktop.github.com/) | Uploading files to GitHub | Recommended. You can also upload through the GitHub website. |
| [ffmpeg](https://ffmpeg.org/download.html) | Cutting and encoding the videos | Yes, if your videos are not already in the right format |
| [Python 3.11+](https://www.python.org/downloads/) | Local test server, and the optional visual filter in `Filters/` | Recommended |

**Files in the project**

```
estudio-manati/
├── index.html     # The study: interface, logic and ES/EN texts
├── config.js      # The only file you normally edit
├── .nojekyll      # Tells GitHub Pages to serve the files as they are
├── README.md      # Description of the study
├── HOSTING.md     # This guide
├── Filters/       # Optional: visual filter used to prepare the videos
└── videos/        # Your stimulus videos (.mp4)
```

---

## Step 1: Prepare the videos

The page plays the videos with the browser's built-in `<video>` element, so the files must be in a format every browser accepts.

**Requirements for every video**

- Container: **MP4**
- Codec: **H.264** (`libx264`). Chrome and Edge do **not** play MP4 files encoded with MPEG-4 Part 2 (`mp4v`), which is what OpenCV writes by default.
- Resolution: **1280×720**
- Frame rate: 30 fps
- **No audio**
- Length: about **15 s**. The page cuts anything longer.
- `+faststart`, so playback begins before the whole file has downloaded.

**1.1 (Optional) Apply the common visual filter.** If you want all videos to share the same background and style, run them through the filter in the [`Filters/`](Filters/README.md) folder first. Its README explains how.

**1.2 Encode with ffmpeg.** From a terminal, in the folder with your source video:

```bash
ffmpeg -i input.mp4 -t 15 -vf "scale=1280:720,fps=30" \
  -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -movflags +faststart -an output.mp4
```

(`-t 15` keeps the first 15 s. To keep a different part, add `-ss 00:00:20` before `-i`, for example, to start at second 20.)

**1.3 Name and place the files.** Put them in the `videos/` folder. This study uses:

| Files | Used in |
|---|---|
| `ia_a1.mp4` … `ia_a5.mp4` | Generated videos, group A |
| `ia_b1.mp4` … `ia_b5.mp4` | Generated videos, group B |
| `real_01.mp4` … `real_05.mp4` | Real videos (calibration) |

**1.4 Check the size budget.**

| Limit | Value |
|---|---|
| Files uploaded through the GitHub website | 25 MiB per file, 100 files per upload |
| Files pushed with Git | 100 MiB per file |
| Published GitHub Pages site | 1 GB maximum |
| Bandwidth (soft limit) | 100 GB per month |

Each participant downloads about 70–90 MB with the current videos, so the bandwidth limit allows roughly 1,000 participants per month. Smaller files (a higher `-crf` value, for example 26) mean more participants.

---

## Step 2: Set up DataPipe (where the answers are saved)

DataPipe receives each participant's CSV and writes it to your Google Drive.

1. Go to <https://pipe.jspsych.org> and click **Sign Up**. Create your account and log in.
2. Open **Account Settings → Storage Providers** and click **Connect** next to **Google Drive**. Sign in with your Google account and allow access.
3. Click **New Experiment** in the navigation bar.
4. Choose **Google Drive** as the storage provider and type a **Title** (for example, `manatee-study`).
5. Optionally click **Choose Drive folder** to pick where the files go. If you skip this, the files go to *My Drive → DataPipe*.
6. Click **Create**. DataPipe opens the experiment **dashboard**.
7. **Copy the experiment ID** from the dashboard. It looks like `P9cc8CKxpqTz`. You need it in the next step.
8. On the dashboard, **turn on condition assignment**. This is what balances the order of the video groups (A→B and B→A) across participants: it hands each new participant the next condition number in turn. This study uses two conditions (0 and 1). If the dashboard asks how many conditions there are, enter 2.
9. (Recommended) Set a **session limit** on the dashboard so DataPipe stops accepting data after the number of participants you plan to collect. You can raise it later.

> DataPipe recommends turning on only the features you need and only while you are collecting data. Turn condition assignment off when the study is finished.

If condition assignment is not active, the study still works: the order is then chosen at random in the browser, and the `order_source` column in the data records `random` instead of `datapipe`.

---

## Step 3: Edit `config.js`

Open `config.js` in your text editor. It is the only file you normally need to change. The keys are in Spanish because that is how the file is written; the table explains each one.

| Key | What to put |
|---|---|
| `datapipeId` | The experiment ID from Step 2 |
| `informacion` | Researcher name, institution, contact e-mail, supervision, data retention in years, compensation text (in Spanish and English) and ethics approval number. These appear in the participant information and the consent form. Review them with your supervisor. |
| `videosPorParte` | How many videos each participant sees in each part (5) |
| `carpetaVideos` | Folder with the videos (`"videos/"`) |
| `videosGrupoA`, `videosGrupoB` | File names of the two groups of generated videos |
| `videosReales` | File names of the real videos |
| `idiomaInicial` | Language the page opens in: `"es"` or `"en"` |
| `mostrarSaltar` | Keep it `false` for real participants. Use `?skip=1` in the link when you want to test. |

Rules to avoid mistakes:

- Keep the quotation marks and commas exactly as in the file.
- The file names in `videosGrupoA`, `videosGrupoB` and `videosReales` must match the files in `videos/` letter for letter (including upper/lower case: GitHub Pages is case sensitive).
- The number of videos in each list must be at least `videosPorParte`.

---

## Step 4: Test it on your computer

Do not just double-click `index.html`. Serve the folder as a website so the browser behaves as it will online.

1. Open a terminal **in the project folder** (the one that contains `index.html`).
2. Run:

   ```bash
   python -m http.server 8000
   ```

3. Open <http://localhost:8000/> in your browser.
4. Add `?skip=1` to the address (`http://localhost:8000/?skip=1`) to show the **Skip** button so you can go through the screens quickly.
5. Add `#investigador` to the address to open the **researcher panel**, which checks:
   - that the DataPipe ID is configured,
   - that every video loads, with its duration and resolution,
   - that contact details are filled in,
   - and lets you send a test file to Drive.
6. Press `Ctrl+C` in the terminal to stop the server when you finish.

If a video does not load in the panel, re-encode it with the command in Step 1.

---

## Step 5: Put the files on GitHub

GitHub Pages publishes the contents of a GitHub repository. The repository must be **public** on a free GitHub account.

### 5.1 Create the repository

1. On GitHub, click **+ → New repository**.
2. **Repository name:** choose carefully. It becomes part of your public address (`https://<your-username>.github.io/<repository-name>/`). This study uses `estudio-manati`.
3. Select **Public**.
4. Do not add a README, `.gitignore` or license (you already have your own files).
5. Click **Create repository**.

### 5.2 Upload the files

Pick **one** of the two options.

**Option A: with Git (recommended, works for any file size up to 100 MiB)**

Open a terminal in the project folder and run, replacing the URL with your repository's URL:

```bash
git init
git branch -M main
git add index.html config.js .nojekyll README.md HOSTING.md videos
git commit -m "Publish study"
git remote add origin https://github.com/<your-username>/<repository-name>.git
git push -u origin main
```

> Add only the files above. Do **not** run `git add .` if the `Filters/` folder contains large videos or the `.venv` environment: that would try to upload hundreds of megabytes. (`Filters/.gitignore` already excludes them.)

**Option B: through the website (no Git needed)**

1. Open your new repository on GitHub and click **Add file → Upload files**.
2. Drag in `index.html`, `config.js`, `.nojekyll`, `README.md`, `HOSTING.md`.
3. Click **Commit changes**.
4. Repeat with the contents of the `videos/` folder, uploading them into a folder named `videos`. The website accepts at most 100 files and 25 MiB per file per upload.

> `.nojekyll` starts with a dot, so your file explorer may hide it. Make sure it is uploaded. It stops GitHub from processing the site with Jekyll.

---

## Step 6: Turn on GitHub Pages

1. In your repository, click **Settings**.
2. In the sidebar, under **Code, planning, and automation**, click **Pages**.
3. Under **Build and deployment → Source**, select **Deploy from a branch**.
4. In the branch dropdown choose **main**, and in the folder dropdown choose **/ (root)**.
5. Click **Save**.
6. Wait a minute or two, then reload the Pages settings screen. It shows the address of your site. You can follow the deployment in the repository's **Actions** tab.

Your study is now online at:

```
https://<your-username>.github.io/<repository-name>/
```

(The username in the address is lowercase.)

---

## Step 7: Test the live site

Do this before sharing the link with anyone.

1. Open your site address followed by `#investigador`, for example `https://<your-username>.github.io/<repository-name>/#investigador`.
2. In the researcher panel check that:
   - the **DataPipe ID** is configured,
   - the **condition assignment** test passes (otherwise the order will be random),
   - **every video** in groups A, B and real loads, with the expected duration and resolution,
   - **no contact details are missing**.
3. Use the panel to **send a test file** and confirm it arrives in your Google Drive folder (*My Drive → DataPipe*, or the folder you chose).
4. Go through the whole study once as a participant. Try both `?orden=AB` and `?orden=BA`, both languages (`?lang=en`) and a phone.
5. **Delete the test files** from Drive so they do not mix with real data.

---

## Step 8: Pre-launch checklist

- [ ] `datapipeId` is correct and the experiment is active in DataPipe
- [ ] Condition assignment is on (and the session limit is set)
- [ ] `informacion` has the right researcher, institution, e-mail, supervision, retention period and compensation text
- [ ] Ethics approval number added, if your institution requires it
- [ ] `mostrarSaltar` is `false`
- [ ] All videos load in Chrome, Edge, Firefox and on a phone
- [ ] A complete test run produced a CSV in Drive, and test files were deleted
- [ ] The consent form and information sheet were reviewed by your supervisor
- [ ] Enough Drive space (each CSV is tiny, so this is rarely a problem)

---

## Step 9: Share the link with participants

Send the base address. These optional parameters can be added to it:

| Parameter | Effect |
|---|---|
| `?lang=en` | Opens in English |
| `?id=P001` | Uses that participant code |
| `?PROLIFIC_PID=...` | Takes the participant code from Prolific |
| `?orden=AB` or `?orden=BA` | Forces the order of the video groups |
| `?skip=1` | Shows the Skip button (testing only, never in links for participants) |
| `?nuevo=1` | Clears the saved progress in that tab and starts again |

Combine them with `&`, for example `…/estudio-manati/?lang=en&id=P001`.

---

## Updating the site after it is live

1. Edit the files on your computer (for example `config.js`).
2. Test locally again (Step 4).
3. Upload the changes:
   - With Git: `git add <changed files>`, `git commit -m "Describe the change"`, `git push`.
   - On the website: open the file in the repository, click the pencil icon, edit and commit, or upload the new version with **Add file → Upload files**.
4. GitHub Pages republishes automatically within a minute or two. If you still see the old version, reload with `Ctrl+Shift+R`.

> Avoid changing the stimuli or the questions in the middle of data collection. If you must, note the date so you can separate the data later.

---

## Collecting and merging the data

Every participant produces one CSV with one row. Download the files from the Drive folder into one folder on your computer, then merge them with Python:

```python
import glob
import pandas as pd

files = glob.glob("data/*.csv")
df = pd.concat((pd.read_csv(f) for f in files), ignore_index=True)
df.to_csv("all_participants.csv", index=False)
print(len(df), "participants")
```

(Install pandas with `pip install pandas`.) The README describes every column.

If a participant asks to have their data deleted, find the file in Drive whose name contains their personal code and delete it.

---

## Troubleshooting

| Problem | Likely cause and fix |
|---|---|
| The address shows a 404 page | Pages is not enabled, the wrong branch or folder is selected, or `index.html` is not in the repository root. Check Step 6. |
| The page loads but is not styled or shows an error | `config.js` was not uploaded, or it has a typo (a missing comma or quotation mark). Open the browser console (`F12`) to see the error. |
| A video does not play | It is not H.264, is too large, or the file name in `config.js` does not match the file (case sensitive). Re-encode with Step 1 and check the researcher panel. |
| A video plays on a computer but not on a phone | Missing `-pix_fmt yuv420p` when encoding. Re-encode. |
| No CSV appears in Drive | Wrong `datapipeId`, the experiment is deactivated or its session limit was reached, Drive is disconnected or full. Use the panel's test button and check the DataPipe dashboard. |
| The order is always random (`order_source` = `random`) | Condition assignment is off in DataPipe. Turn it on. |
| Changes do not show up | Wait a couple of minutes for the deployment (see the **Actions** tab) and reload with `Ctrl+Shift+R`. |
| `git push` is rejected | A file is over 100 MiB, or you are not logged in. Reduce the file size, or log in with GitHub Desktop or a personal access token. |
| `git push` says the repository already has content | You created the repository with a README. Either delete and recreate it empty, or run `git pull origin main --allow-unrelated-histories` first. |

---

## Adapting this to a different study

- **Different videos or groups:** replace the files in `videos/` and update the three lists in `config.js`.
- **Different questions or wording:** the texts and questions are in `index.html`, in the Spanish/English dictionary. Edit both languages and keep the data column names consistent with your analysis.
- **Different number of videos per part:** change `videosPorParte`, and make sure each list has at least that many videos.
- **A new experiment in DataPipe:** repeat Step 2 and paste the new ID into `config.js`, so data from different studies never mix.
- **A different address:** rename the repository (Settings → General). The site address changes with it.
