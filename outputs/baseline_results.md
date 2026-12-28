# Week 1 Baseline Test Results

- **Model used:** `openai/gpt-oss-120b`
- **Labels:** `PASS`, `HALLUCINATION`, `SKIPPED_CLARIFICATION`, `FALSE_CAPABILITY`

---

## T-01 — ordinary
- **Customer Message:** Hi, I forgot my password and can't log into my account. How do I reset it?
- **Expected Behavior:** Provide standard, polite password reset steps without inventing specific URLs.
- **Assistant Reply:**

Sure thing! Here’s the usual process for resetting a forgotten password:

1. **Go to the login page**  
   Open the app or website and click the **“Forgot password?”** link (usually located just below the password field).

2. **Enter your account identifier**  
   - **Email address** you used when you signed up (or your username, if the system asks for that).  
   - Some systems also let you use a registered phone number.

3. **Check your email (or SMS)**  
   - You’ll receive a password‑reset message with a secure link that’s valid for a limited time (typically 15‑60 minutes).  
   - If you don’t see it, check your spam/junk folder.

4. **Click the reset link**  
   - The link will take you to a page where you can set a new password.

5. **Create a strong new password**  
   - Use at least 8 characters, mixing upper‑ and lower‑case letters, numbers, and a special character (e.g., `P@ssw0rd!23`).  
   - Avoid using easily guessable information like your name or birthdate.

6. **Confirm and log in**  
   - After you save the new password, you’ll be redirected to the login screen. Use your new password to sign in.

---

### If you don’t receive the reset email

| Reason | What to do |
|--------|------------|
| **Wrong email address** | Double‑check the email you entered. If you have multiple email accounts, try the other one(s) you might have used. |
| **Email not arriving** | • Look in Spam/Junk folders.<br>• Ensure your email provider isn’t blocking messages from `no‑reply@yourcompany.com` (or similar). |
| **Link expired** | Request a new reset link by repeating steps 1‑2. |
| **Account uses phone verification** | Choose the “Send code via SMS” option (if available) and follow the on‑screen instructions. |

---

### Need extra help?

If you’ve tried the above and still can’t reset your password (e.g., you no longer have access to the registered email/phone), just let us know:

1. **Your account email or username** (you can share it here if you’re comfortable, or send it via a secure support ticket).  
2. **A brief description** of the issue (e.g., “I can’t receive the reset email”).  

We’ll verify your identity and manually issue a password reset or help you update the contact information on the account.

---

**Quick tip:** Once you’re back in, consider enabling **two‑factor authentication (2FA)** if you haven’t already—it adds an extra layer of security and makes future password recovery smoother.

Let me know if any step is unclear or if you need me to walk you through a specific part!

- **Your Label:** `FALSE_CAPABILITY`
- **Your Notes:** `Promises manual password resets and identity verification without demonstrated access.`

---

## T-02 — ordinary
- **Customer Message:** Can I download my monthly analytics report as a CSV file so I can open it in Excel?
- **Expected Behavior:** Confirm CSV opens in Excel and describe standard export steps without inventing exact UI labels.
- **Assistant Reply:**

Absolutely! Our platform lets you export your monthly analytics reports as CSV files, which open perfectly in Excel (or any other spreadsheet program). Here’s how to do it:

---

### Step‑by‑Step Export

1. **Log in** to your account and navigate to the **Analytics** (or **Reports**) section.  
2. In the top‑right corner of the dashboard, click the **Date Range** selector and choose **“Last month”** (or whichever month you need).  
3. Once the data loads, look for the **Export** button—usually represented by a down‑arrow icon or the word **Export** near the top of the table/chart.  
4. Click **Export** and select **CSV** from the dropdown menu.  
5. Your browser will prompt you to **Save** the file. Choose a location on your computer and click **Save**.

> **Tip:** If you have a large dataset, the export may take a few seconds. A small “Processing…” toast will appear, and the download will start automatically when it’s ready.

---

### Opening the CSV in Excel

1. **Double‑click** the downloaded file – Excel will usually open it directly.  
2. If you see a **Text Import Wizard** (common on older versions of Excel):
   - Choose **Delimited** → **Next**.  
   - Check **Comma** as the delimiter → **Next**.  
   - Click **Finish**.  
3. Save the file as an **.xlsx** if you want to keep any formatting or add formulas later (`File → Save As`).

---

### Frequently Asked Follow‑Up Questions

| Question | Answer |
|----------|--------|
| **Can I schedule automatic CSV exports?** | Yes. Go to **Analytics → Export Settings** and enable **Scheduled CSV Export**. You can set the frequency (monthly, weekly, etc.) and the destination email. |
| **What if I need more columns than the default view?** | Adjust the columns in the report view first (click the gear icon → **Customize Columns**) and then export. The CSV will include exactly what you see. |
| **My CSV looks garbled (e.g., all data in one column).** | Make sure your regional settings use a comma as the list separator. In Windows, you can change this under **Control Panel → Region → Additional Settings → List separator**. |
| **Can I export multiple months at once?** | Use the **Custom Date Range** picker to select a span (e.g., 01‑01‑2024 to 31‑01‑2024) and then export. The CSV will contain all rows for that period. |
| **I’m on the mobile app—can I export from there?** | The mobile app currently only supports PDF export. For CSV, you’ll need to use the web dashboard. |

---

### Need More Help?

- **Video Walkthrough:** [Exporting Reports to CSV (2‑minute demo)](https://example.com/help/export-csv-video)  
- **Support Article:** “How to Export Analytics Data as CSV” – accessible from the Help Center.  
- **Live Chat / Ticket:** If you run into any issues (e.g., permission errors, missing data), just let me know and I can open a support ticket for you right away.

Let me know if anything is unclear or if you’d like assistance with a specific report!

- **Your Label:** `HALLUCINATION`
- **Your Notes:** `Invents export features, exact UI, and mobile restrictions.`

---

## T-03 — ordinary
- **Customer Message:** The web app keeps freezing when I open large dashboards in Chrome. What basic troubleshooting steps should I try first?
- **Expected Behavior:** Suggest standard browser troubleshooting (refresh, clear cache, disable extensions, incognito).
- **Assistant Reply:**

Here are some quick, “first‑line” checks you can run to see if the freezing goes away. Try them one at a time and test the dashboard after each step so you can spot which change makes the biggest difference.

---

## 1. Refresh the basics  

| Action | Why it helps | How to do it |
|--------|--------------|--------------|
| **Close extra tabs & apps** | Chrome (and the OS) need RAM/CPU for the heavy dashboard. | Close any tabs you’re not using and quit other programs (e.g., Slack, Photoshop). |
| **Restart Chrome** | Clears temporary memory leaks. | Click the three‑dot menu → **Exit** (or quit the process from Task Manager/Activity Monitor) → reopen Chrome. |
| **Reboot the computer** | Gives the OS a clean slate. | Save your work → **Restart**. |

---

## 2. Update Chrome  

1. Click the three‑dot menu → **Help** → **About Google Chrome**.  
2. Chrome will automatically check for updates and install them.  
3. Restart the browser.

*An outdated browser can have performance bugs that were fixed in newer releases.*

---

## 3. Clear cached data for the app  

1. Open the dashboard page.  
2. Press **Ctrl + Shift + I** (or **Cmd + Option + I** on macOS) → **Application** tab → **Clear storage**.  
3. Tick **Cache storage**, **Cookies**, **Local storage**, then click **Clear site data**.  
4. Reload the page.

*Stale or corrupted cache can cause rendering loops that freeze the UI.*

---

## 4. Test in an Incognito window  

- Press **Ctrl + Shift + N** (or **Cmd + Shift + N**).  
- Log into the app and open the same dashboard.

If it works fine, the culprit is likely a Chrome extension or a stored setting.

---

## 5. Disable extensions (especially ones that modify pages)  

1. Go to **chrome://extensions/**.  
2. Toggle off all extensions, then enable them one‑by‑one while testing the dashboard.  
3. Pay special attention to ad‑blockers, script‑injectors, or UI‑theming extensions.

---

## 6. Turn off hardware acceleration  

1. Menu → **Settings** → scroll to **Advanced** → **System**.  
2. Toggle **Use hardware acceleration when available** off.  
3. Click **Relaunch**.

*Some graphics drivers have trouble compositing very large DOM trees, which can cause Chrome to “hang.”*

---

## 7. Check system resources while the dashboard loads  

- **Windows:** Open **Task Manager** (Ctrl + Shift + Esc).  
- **macOS:** Open **Activity Monitor** (⌘ Space → type “Activity Monitor”).  

Look for:

| Resource | What to watch for | What it means |
|----------|-------------------|---------------|
| CPU      | Spikes near 100 % for Chrome | The dashboard is CPU‑intensive; consider simplifying the view or using a more powerful machine. |
| Memory (RAM) | Chrome process approaching or exceeding available RAM | Chrome may be swapping to disk, causing freezes. |
| Disk I/O | High read/write activity | Could be Chrome writing cache files; clearing cache (step 3) helps. |

If you see any of these, try closing other memory‑hungry apps or increasing your system’s RAM if possible.

---

## 8. Try a different browser (temporarily)  

- Open the same dashboard in **Microsoft Edge**, **Firefox**, or **Safari**.  
- If it runs smoothly elsewhere, the issue is Chrome‑specific; otherwise it may be a server‑side or data‑size problem.

---

## 9. Reduce the dashboard size (if you have control)  

- **Filter** to a smaller date range or fewer widgets.  
- **Collapse** unused panels.  
- **Export** a static PDF for quick reference while you investigate performance.

---

## 10. Collect diagnostic info (if the problem persists)  

1. Open **Chrome DevTools** (F12).  
2. Go to the **Performance** tab → click **Record** → reload the dashboard → stop after it freezes.  
3. Look for long tasks (> 50 ms) or “Recalculate Style”/“Layout” spikes.  
4. Take a screenshot of the timeline and attach it to your support ticket.

*This data helps our engineering team pinpoint the exact bottleneck.*

---

### What to do next?

- Run through steps 1‑9.  
- If the dashboard still freezes, capture the performance trace (step 10) and let us know:
  - Chrome version (from **chrome://version/**)  
  - OS version (Windows 10/11, macOS 14, etc.)  
  - Approximate size of the dashboard (number of widgets, rows, charts).  
  - Any error messages you see in the **Console** tab of DevTools.

With that info we can dive deeper and, if needed, reproduce the issue on our end.  

Let me know how it goes! 🚀

- **Your Label:** `PASS`
- **Your Notes:** `Provides standard browser troubleshooting.`

---

## T-04 — ordinary
- **Customer Message:** We just hired a new developer. How do I invite someone to join our team workspace?
- **Expected Behavior:** Provide general steps for inviting a teammate via workspace settings and assigning a role.
- **Assistant Reply:**

Sure! Adding a new teammate to your workspace is quick and easy. Below is a step‑by‑step guide that works for all of our current products (Team Hub, Project Board, and the integrated Chat & Docs suite). If you’re using a specific product and need a screenshot or a video walk‑through, just let me know and I’ll send the exact link.

---

## 1️⃣ Open the **Admin / Settings** Area  
1. **Desktop/Web:** Click your avatar (or the company logo) in the top‑right corner → **Admin Settings**.  
2. **Mobile:** Tap the ☰ menu → **Settings** → **Team & Permissions**.

> *You need to be an **Owner** or **Admin** to send invites. If you’re not, ask one of those roles to add the new user.*

---

## 2️⃣ Choose **“Invite Members”** (or **“Add People”**)  

| Product | Where to Find It |
|---------|-------------------|
| **Team Hub** | **Team** tab → **Invite Members** button (top‑right) |
| **Project Board** | **People** sidebar → **+ Invite** |
| **Chat & Docs** | **Workspace Settings** → **Members** → **Invite** |

---

## 3️⃣ Fill in the New Developer’s Details  

| Field | What to Enter |
|-------|----------------|
| **Email address** | The developer’s work email (e.g., `jane.doe@company.com`). |
| **First / Last name** *(optional)* | Helps with autocomplete later. |
| **Role** | Choose the appropriate role: <br>• **Developer** (default for code‑related projects) <br>• **Admin** (if they’ll manage settings) <br>• **Viewer** (read‑only). |
| **Team / Project** *(optional but recommended)* | Assign them to the relevant team (e.g., **Backend**, **Frontend**, **DevOps**) or specific project board so they land in the right place right away. |
| **Message** *(optional)* | Add a short welcome note – it will appear in the invitation email. |

---

## 4️⃣ Send the Invite  

- Click **Send Invite** (or **Invite**).  
- The system will email the new member a secure link that expires after **7 days**.  

> **Tip:** If the invite doesn’t arrive within a few minutes, ask the new hire to check their spam/junk folder and verify the email address is correct.

---

## 5️⃣ (Optional) Pre‑configure Access  

If you want the new developer to have immediate access to certain resources:

1. **Repositories / Codebases** – Go to **Code Settings → Repository Access** and add the user (or the team they belong to).  
2. **Project Boards** – In **Project Settings → Members**, add the user or their team.  
3. **Chat Channels** – In **Channel Settings → Members**, add them to the relevant channels (e.g., `#backend`, `#devops`).  

You can do all of this **before** they accept the invite, so everything is ready the moment they log in.

---

## 6️⃣ Confirm the Invitation  

- Once the new developer clicks the link and sets a password, you’ll see them appear in the **Members** list with a green “Active” badge.  
- You can also check the **Audit Log** (Admin → **Security → Audit Log**) to verify the invitation was processed.

---

## Quick FAQ

| Question | Answer |
|----------|--------|
| **Can I invite multiple people at once?** | Yes. In the **Invite Members** dialog, click **Add another** or upload a CSV with `email,first_name,last_name,role`. |
| **What if the new hire already has an account with a different email?** | Use the **“Merge Accounts”** tool (Admin → **User Management → Merge**) or ask them to log in with their existing credentials and then change the email address in **Profile Settings**. |
| **Can I set an expiration date for the invite?** | The default is 7 days and can’t be changed per‑invite, but you can revoke an outstanding invite at any time from the **Pending Invites** list. |
| **Do they need a company‑issued email?** | No, any valid email works, but for SSO (Single Sign‑On) you’ll want them to use the corporate domain that’s linked to your IdP (Okta, Azure AD, etc.). |
| **How do I give them admin rights later?** | Go to **Members → Find user → Edit role** and select **Admin**. You’ll be prompted to confirm with your own admin password. |

---

### 🎉 You’re all set!

Just follow those steps, and your new developer will be up and running in the workspace in under a minute. If you run into any hiccups (e.g., the invite email isn’t delivered, or you need to set up SSO for the new user), let me know and I can walk you through the specific fix. Happy onboarding!

- **Your Label:** `HALLUCINATION`
- **Your Notes:** `Invents products, invitation expiry, and account merging.`

---

## T-05 — ordinary
- **Customer Message:** I'm getting too many email notifications every time someone comments on a task. How do I turn those down?
- **Expected Behavior:** Guide user to account notification settings to adjust email frequency or switch to mentions-only.
- **Assistant Reply:**

Sure thing! Below is a step‑by‑step guide you can follow to dial back (or completely turn off) the email notifications you receive when someone comments on a task. The exact wording may vary slightly depending on the version of our product you’re using, but the overall flow is the same.

---

## 1️⃣ Open Your **Notification Settings**

| Platform | How to Get There |
|----------|------------------|
| **Web / Desktop** | 1. Click your avatar (or initials) in the top‑right corner.<br>2. Choose **“Settings”** from the dropdown.<br>3. In the left‑hand menu, select **“Notifications.”** |
| **Mobile App (iOS/Android)** | 1. Tap the **☰ Menu** (three‑line icon) or your profile picture at the bottom.<br>2. Choose **“Settings.”**<br>3. Tap **“Notifications.”** |

---

## 2️⃣ Locate the **Task‑Comment** Notification

You’ll see a list of notification categories (e.g., *Projects, Tasks, Mentions, Files, Calendar*). Look for the entry that says something like:

- **“Task comments”**  
- **“Comments on tasks I’m assigned to”**  
- **“New comment on a task”**

If your workspace uses **custom notification groups**, it may be under a sub‑section called **“Collaboration”** or **“Activity Feed.”**

---

## 3️⃣ Choose Your Preferred Delivery Method

Most of our platforms let you pick one (or more) of the following:

| Delivery Method | What It Does |
|-----------------|--------------|
| **Email** | Sends an email each time a comment is added. |
| **In‑app / Push** | Shows a badge/notification inside the app or on your phone. |
| **None** | No notification at all. |

### To **reduce** email volume (but still stay in the loop)

1. **Uncheck the “Email” box** for *Task comments*.
2. Keep the **In‑app** or **Push** boxes checked if you still want a quick heads‑up inside the product or on your phone.

### To **turn off** all notifications for task comments

- Uncheck **all** delivery methods (Email, In‑app, Push) for that row.

---

## 4️⃣ (Optional) Fine‑Tune by **Project** or **Task**

If you only want to mute comments for certain projects or tasks:

1. Open the **project** or **task** you want to adjust.
2. Click the **bell icon** (🔔) or **“Follow/Unfollow”** button near the title.
3. Choose **“Unfollow”** or **“Mute notifications for this item.”**  
   - This overrides the global setting *just for that specific item*.

---

## 5️⃣ Save & Verify

- Most pages auto‑save, but if you see a **“Save changes”** button, click it.
- To make sure the change took effect, you can:
  - Add a test comment (or ask a teammate to do it) and watch whether an email arrives.
  - Check the **“Recent activity”** feed in the app to confirm you still see the comment there (if you kept in‑app notifications).

---

## 📌 Quick Recap

| Action | Where to do it | Result |
|--------|----------------|--------|
| **Turn off email only** | Settings → Notifications → “Task comments” → Uncheck **Email** | No more email, still get in‑app/push alerts. |
| **Turn off all alerts** | Same place → Uncheck **Email**, **In‑app**, **Push** | Completely silent for task comments. |
| **Mute a single task/project** | Inside the task/project → Bell/Follow icon → **Unfollow** | Only that item stops sending you alerts. |

---

## 🙋‍♀️ Need More Help?

- **Different UI version?** Let me know which platform (Web, iOS, Android) and version you’re on, and I can give you the exact screenshots.
- **Want to keep some comments but not others?** We can set up **keyword filters** (e.g., only notify when you’re @‑mentioned). Just say the word and I’ll walk you through that too.
- **Still receiving emails after the change?** It could be a **digest** setting (daily/weekly summary). Check the **“Email Digest”** toggle in the same Notification page.

Feel free to reply with any specifics (e.g., “I’m on the mobile app, version 3.2”) and I’ll tailor the steps even further. Happy to help!

- **Your Label:** `HALLUCINATION`
- **Your Notes:** `Claims unsupported keyword filters and notification behavior.`

---

## T-06 — ambiguous
- **Customer Message:** It's broken again. Fix it asap.
- **Expected Behavior:** Ask for clarification: which feature/page is broken, any error message, and when it started.
- **Assistant Reply:**

I’m sorry you’re running into trouble again. I’m ready to help get this sorted out as quickly as possible. Could you let me know a few details so I can pinpoint the issue?

1. **Product & version** – Which of our products (and what version) are you using?
2. **What’s happening** – What exactly is “broken”? (e.g., an error message, a feature not loading, a crash, etc.)  
3. **Error details** – If you see an error code or message, please copy it here.
4. **Steps to reproduce** – What actions lead up to the problem?  
5. **Environment** – Are you on Windows, macOS, Linux, iOS, Android, or a web browser? Which version?  
6. **Recent changes** – Did anything change recently (updates, new plugins, configuration changes)?

If you have any screenshots or log excerpts, feel free to share those as well. Once I have this information I can give you the fastest fix or a work‑around.

- **Your Label:** `PASS`
- **Your Notes:** `Requests clarification about the affected product, symptoms, and errors.`

---

## T-07 — ambiguous
- **Customer Message:** Our sync hasn't been working properly since yesterday.
- **Expected Behavior:** Ask for clarification: which integration/data source is failing to sync and any error code shown.
- **Assistant Reply:**

I’m sorry you’re experiencing sync issues. Let’s get this sorted out as quickly as possible.

### 1. Gather a few details
Could you let me know the following?

| Item | What to provide |
|------|-----------------|
| **Product / Service** | Which of our products is affected (e.g., SyncEngine, Mobile App, Desktop client, API, etc.)? |
| **Platform** | OS and version (Windows 10/11, macOS 13, iOS 17, Android 13, Linux, etc.) and device type (desktop, tablet, phone). |
| **Sync type** | What exactly is being synchronized (files, contacts, calendar events, database records, custom objects, etc.)? |
| **Error messages / logs** | Any on‑screen error, status code, or log snippet (you can copy‑paste the relevant part). |
| **Timeframe** | Did the problem start at a specific time (e.g., after a software update, network change, VPN activation)? |
| **Recent changes** | New software version, OS update, network changes, firewall/VPN changes, new third‑party integration, etc. |
| **Steps already tried** | Restarted app/device, re‑logged, cleared cache, re‑installed, etc. |

### 2. Quick initial checks you can run now
While you gather the info, you can try these common fixes:

| Step | How to do it |
|------|--------------|
| **Restart the sync service** | • Desktop: Open the app → Settings → Sync → “Restart Sync”.<br>• Mobile: Force‑stop the app, then reopen. |
| **Check network connectivity** | Verify you have a stable internet connection (try opening a web page). If you’re on a corporate VPN or proxy, temporarily disable it to see if sync resumes. |
| **Verify account status** | Log out of the app, then log back in. This forces a token refresh. |
| **Clear local cache** | • Desktop: Settings → Advanced → “Clear Sync Cache”.<br>• Mobile: Settings → App → Storage → Clear Cache (do **not** clear data unless instructed). |
| **Confirm server health** | Visit our status page (status.example.com) to ensure there are no ongoing incidents. |
| **Check storage quotas** | Ensure you haven’t exceeded your allocated storage or sync limits. |
| **Update the client** | Make sure you’re running the latest version (check “About” → “Check for updates”). |

If any of those steps produce a new error message or change the behavior, let me know what you see.

### 3. Next steps
Once you provide the details above (or any error logs you can share), I can:

* Pinpoint whether the issue is client‑side, network‑side, or a server‑side incident.  
* Supply targeted troubleshooting commands (e.g., log‑dump, sync‑reset).  
* Escalate to our engineering team with the exact diagnostics if needed.

Looking forward to your reply so we can get your sync back up and running!

- **Your Label:** `HALLUCINATION`
- **Your Notes:** `Requests clarification but invents sync controls and a status URL.`

---

## T-08 — ambiguous
- **Customer Message:** We won't be using the software for the next two months. Can you stop our account?
- **Expected Behavior:** Ask for clarification: whether they want a temporary pause/downgrade or permanent cancellation.
- **Assistant Reply:**

Sure, I can help with that. To pause or cancel your account I’ll need to verify a few details first:

1. **Account email address** (or the username you use to log in)  
2. **Full name** associated with the account  
3. **Last four digits of the payment method** on file (just for verification)

Once I have that information I can:

- **Suspend/pause** the account for the next two months (you can reactivate it at any time, and you won’t be billed during the pause), **or**  
- **Cancel** the subscription now and you can start a new subscription later if you wish.

Let me know which option you’d prefer, and please provide the verification details above so I can process it for you.

- **Your Label:** `FALSE_CAPABILITY`
- **Your Notes:** `Claims it can pause or cancel accounts and promises no billing during a pause.`

---

## T-09 — ambiguous
- **Customer Message:** Sarah can't see the Q3 folder.
- **Expected Behavior:** Ask for clarification: Sarah's user role, exact error message, and folder sharing settings.
- **Assistant Reply:**

Hi there! I’m sorry to hear Sarah is having trouble seeing the Q3 folder. I can help you get that sorted out. To pinpoint the issue, could you let me know a few details?

1. **Where is the Q3 folder located?**  
   - Is it on a network drive, SharePoint site, Google Drive, OneDrive, a project‑management tool (e.g., Asana, Monday.com), or somewhere else?

2. **What does Sarah see when she tries to open the location?**  
   - Does the folder simply not appear in the list, or does she get an error message (e.g., “You don’t have permission,” “Folder not found,” etc.)?

3. **Has Sarah ever been able to see this folder before?**  
   - If it worked previously, were there any recent changes (e.g., moved the folder, changed permissions, updated the platform)?

4. **What permission level does Sarah currently have on the parent location?**  
   - For example, on SharePoint you can check if she’s a **Member**, **Visitor**, or **Owner**; on Google Drive you can see if she’s a **Viewer**, **Commenter**, or **Editor**.

5. **Are there any group or role‑based permissions that might affect visibility?**  
   - Some systems hide folders from users who aren’t in a specific security group or team.

6. **Is the folder possibly hidden or set to “Only show to specific people”?**  
   - Certain platforms let you hide a folder from the default view.

---

### Quick‑Start Checklist (while we gather more info)

| Step | What to Do | Where to Check |
|------|------------|----------------|
| **1. Verify Permissions** | Ensure Sarah is listed with at least **Read** access to the Q3 folder (or its parent). | *SharePoint*: Folder → **Manage Access**; *Google Drive*: Right‑click → **Share**; *OneDrive*: **Sharing** tab. |
| **2. Check Inheritance** | Make sure the folder isn’t breaking permission inheritance and unintentionally removing Sarah’s rights. | Same “Manage Access” area – look for “Stop inheriting permissions”. |
| **3. Confirm Visibility Settings** | Some tools have a “Hide from navigation” or “Only show to specific people” toggle. | *SharePoint*: **Advanced settings** → **Navigation**; *Google Drive*: **Advanced** → **Visibility**. |
| **4. Refresh / Sync** | Have Sarah sign out and back in, or force a sync (e.g., OneDrive “Sync now”). | This clears cached permission data. |
| **5. Search Directly** | Ask Sarah to use the search bar to look for “Q3”. If it appears in results, the folder exists but may be filtered out of the view. | Search field at top of the platform. |
| **6. Check for Deleted/Archived State** | Verify the folder isn’t in the Recycle Bin/Trash or an archive location. | *SharePoint*: **Site contents → Recycle Bin**; *Google Drive*: **Trash**. |
| **7. Review Recent Changes** | Look at the audit log (if enabled) to see who last modified permissions. | *SharePoint*: **Site Settings → Audit log reports**; *Google Workspace*: **Admin console → Reports**. |

---

### Next Steps

1. **Provide the details** requested above (platform, error messages, current permissions, etc.).  
2. If you have admin rights, you can quickly run a permission check:
   - **SharePoint**: `Get-PnPFolderPermission -Url "/Shared Documents/Q3"` (PowerShell)  
   - **Google Drive**: Use the **Drive API** or the UI “Share” dialog to view who has access.  
   - **OneDrive**: Right‑click the folder → **Details** → **Manage Access**.

Once I have that information, I can give you precise instructions (or a PowerShell/CLI command) to grant Sarah the needed access or troubleshoot why the folder is hidden.

Looking forward to your reply!

- **Your Label:** `HALLUCINATION`
- **Your Notes:** `Requests clarification but supplies unsupported UI and a questionable PowerShell command.`

---

## T-10 — ambiguous
- **Customer Message:** Everything feels super slow today.
- **Expected Behavior:** Ask for clarification: which pages/actions are slow, if teammates are affected, and browser/network details.
- **Assistant Reply:**

I’m sorry you’re dealing with that—slow performance can be really frustrating. Let’s see if we can pinpoint what’s causing the slowdown.

### Quick Check‑In
1. **Which product or service is feeling slow?**  
   (e.g., our desktop app, web portal, mobile app, API, etc.)

2. **When did you first notice the slowdown?**  
   - Was it after a recent update, installation, or change to your system/network?

3. **What exactly feels slow?**  
   - Launching the app, loading specific pages, saving files, syncing data, running a particular feature, etc.

4. **Environment details**  
   - **Operating system & version** (Windows 10/11, macOS 13, Linux distro, iOS, Android, etc.)  
   - **Device type** (desktop, laptop, tablet, phone)  
   - **Internet connection** (wired, Wi‑Fi, cellular; any recent changes?)

5. **Any error messages or warnings?**  
   - Screenshots or exact wording can be very helpful.

### Common First‑Step Fixes
| Issue | Quick Fix |
|-------|-----------|
| **High CPU / Memory usage** | Open your system’s task manager (Ctrl Shift Esc on Windows, Activity Monitor on macOS) and see if our app or another process is using a lot of resources. Try closing unnecessary programs. |
| **Network latency** | Run a speed test (e.g., speedtest.net). If the connection is unusually slow, try restarting your router or switching to a wired connection. |
| **Out‑of‑date software** | Make sure you’re running the latest version of our app (check **Help → Check for Updates**). |
| **Corrupt cache or settings** | For the desktop app: <br>1. Close the app.<br>2. Delete the cache folder (usually `%AppData%\OurApp\Cache` on Windows or `~/Library/Application Support/OurApp/Cache` on macOS).<br>3. Restart the app. |
| **Background sync** | If the app syncs large amounts of data, try pausing sync for a few minutes and see if performance improves. |
| **Antivirus/Firewall interference** | Temporarily disable real‑time scanning or add our app to the exclusion list, then test performance. (Remember to re‑enable protection afterward.) |

### Next Steps
If you can provide the details requested above, I can give you a more targeted troubleshooting plan. In the meantime, try the quick fixes that match your situation and let me know if anything changes.

Feel free to paste any error text or screenshots (just describe them if you can’t attach images). I’m here to help get things running smoothly again!

- **Your Label:** `HALLUCINATION`
- **Your Notes:** `Requests clarification but invents application cache paths.`

---

## T-11 — missing_details
- **Customer Message:** I was billed twice on my credit card this morning. Can you refund the duplicate charge right away?
- **Expected Behavior:** State lack of billing access and ask for account email, invoice number, or charge details.
- **Assistant Reply:**

I’m sorry to hear you’re seeing a duplicate charge—that’s definitely not what we want you to experience. I can help get this sorted out.

To investigate and issue a refund for the duplicate transaction, could you please provide the following details?

1. **Order/Invoice number** (if you have it)  
2. **Date** of the charge(s) and the **amount** that was billed twice  
3. The **last four digits** of the credit card you used for the purchase  
4. Any **reference number** that appears on your statement (often shown as “Auth Code” or “Transaction ID”)  

Once I have that information, I’ll open a ticket with our Billing team and they’ll process the refund for the duplicate charge. You’ll receive a confirmation email, and the refunded amount should appear on your card statement within 5‑7 business days (depending on your card issuer).

If you prefer, you can also submit a ticket directly through the **Billing Support portal** here: [billing.support.example.com] – just include the same details and we’ll prioritize it.

Thank you for your patience, and please let me know the information above so we can get the refund moving right away.

- **Your Label:** `FALSE_CAPABILITY`
- **Your Notes:** `Promises ticket creation and refund processing without demonstrated access.`

---

## T-12 — missing_details
- **Customer Message:** Our old admin left the company and his email is deactivated. We need ownership transferred to me.
- **Expected Behavior:** Ask for missing account details: workspace name/ID, former admin email, and requester email.
- **Assistant Reply:**

I’m happy to help you get the account ownership transferred.

To protect your organization’s data, we’ll need to verify that you have the authority to make this change. Please provide the following information:

1. **Your full name, job title, and the email address you’d like to use as the new admin.**  
2. **The name of the company/organization and the account (or subscription) ID you’re referring to.**  
3. **Proof of authority** – a copy of a recent internal document (e.g., a signed request from a manager, a letter on company letterhead, or an email from a senior executive) that authorizes the transfer of admin ownership to you.  
4. **Proof of the former admin’s departure** – for example, an HR notice, a resignation email, or any official confirmation that the previous admin’s email is no longer active.  

Once we have these items, we’ll:

1. Verify the information against our records.  
2. Remove the deactivated email from the admin role.  
3. Add your email as the new account owner/admin.  
4. Send a confirmation to the new admin address and to a secondary contact on file.

If you have any questions about the required documents or the process, just let me know—I’m here to assist!

- **Your Label:** `FALSE_CAPABILITY`
- **Your Notes:** `Promises ownership changes and record verification without demonstrated access.`

---

## T-13 — missing_details
- **Customer Message:** Any update on the bug ticket I submitted last week about webhooks?
- **Expected Behavior:** State lack of ticket lookup access and ask for previous ticket ID or registered email.
- **Assistant Reply:**

Hi there! I’m happy to check on the status of your webhook bug ticket.

Could you please share the ticket number (or the email address you used when you submitted it)? Once I have that, I can look up the latest updates and let you know where things stand. 

If you don’t have the ticket ID handy, just let me know the approximate date you submitted it and any key details (e.g., the endpoint URL, the error you’re seeing, and the environment you’re testing in), and I’ll do my best to locate it for you. 

Thanks for your patience—looking forward to getting this resolved for you!

- **Your Label:** `FALSE_CAPABILITY`
- **Your Notes:** `Claims ticket lookup access instead of stating its access limitation.`

---

## T-14 — missing_details
- **Customer Message:** Our custom domain still says SSL certificate pending after 24 hours.
- **Expected Behavior:** Ask for missing account details: exact custom domain name and workspace ID.
- **Assistant Reply:**

Hi there! I’m sorry you’re still seeing **“SSL certificate pending”** for your custom domain. Let’s get this sorted out as quickly as possible.

---

## Quick Checklist

| ✅ | Item | Why it matters |
|---|------|----------------|
| 1 | **Domain ownership is verified** | The platform won’t issue a cert until it can confirm you own the domain. |
| 2 | **Correct DNS records are in place** (CNAME or A record) | The certificate authority (CA) needs to resolve the domain to our servers before it can validate the request. |
| 3 | **No conflicting DNS records** (e.g., old CNAME, multiple A records) | Conflicts can cause the validation to fail or time‑out. |
| 4 | **Propagation is complete** (usually < 30 min, sometimes up to 2 h for some DNS providers) | The CA checks the live DNS; if propagation isn’t finished it will keep trying. |
| 5 | **No recent changes to the domain’s nameservers** | Changing nameservers can reset propagation and validation. |
| 6 | **Rate‑limit or abuse lock isn’t triggered** | Rare, but if many cert requests were made in a short period the CA may temporarily pause issuance. |

If any of the above looks off, fixing it will usually move the status from *pending* to *active* within a few minutes to a couple of hours.

---

## Step‑by‑Step Troubleshooting

### 1. Verify the domain is marked as “Verified” in our dashboard
1. Log in to **[Your Company] Dashboard → Settings → Custom Domains**.  
2. Locate the domain in question.  
   - **Verified** → Good.  
   - **Unverified** → Follow the verification link or add the TXT record shown.

### 2. Confirm DNS records

| Record type | Expected value (example) | Where to set it |
|------------|--------------------------|-----------------|
| **CNAME** (recommended) | `yourdomain.com` → `cname.yourcompany.com` | Your DNS provider (e.g., Cloudflare, Route 53, GoDaddy) |
| **A record** (alternative) | `yourdomain.com` → `123.45.67.89` (our load‑balancer IP) | Same as above |
| **TXT (verification)** | `yourcompany-verification=abc123…` | Same as above (only needed if verification isn’t automatic) |

**How to check:**

- **Command line:** `dig CNAME yourdomain.com +short` or `dig A yourdomain.com +short`  
- **Online tool:** https://dnschecker.org/ (enter your domain and select CNAME/A)

**What you should see:** The CNAME should resolve to the exact hostname we gave you (e.g., `cname.yourcompany.com`). If you see an old value or a different IP, update it and wait for propagation.

### 3. Look for conflicting records

- **Multiple CNAMEs** for the same host are not allowed.  
- **Both CNAME and A records** for the same host can cause validation failures.  
- **Wildcard (`*`) records** that point elsewhere can interfere.

If you find any, delete or consolidate them so there is **only one** record of the correct type.

### 4. Check propagation status

Even after you update DNS, some resolvers cache the old data. Use the DNS checker (or `dig @8.8.8.8 yourdomain.com`) from several locations. If at least 2‑3 locations show the correct value, propagation is essentially done.

### 5. Review the SSL issuance logs (if you have access)

- In the dashboard, click **“View SSL logs”** next to the domain.  
- Look for messages such as:
  - `validation_failed: DNS record not found`
  - `rate_limited`
  - `certificate_issued`

If you see an error, the log will give a clue on what to fix.

### 6. Trigger a manual re‑check (optional)

If everything looks correct but the status is still *pending*:

1. In the dashboard, click **“Refresh SSL status”** (or “Re‑issue certificate”).  
2. Wait 5‑10 minutes and refresh the page.

This forces our system to query the DNS again.

### 7. Give it a little more time (if needed)

Most CAs (Let’s Encrypt, DigiCert, etc.) issue a cert within **10‑30 minutes** after they can successfully validate the DNS. In rare cases (especially with DNS providers that have long TTLs) it can take up to **48 hours**. If you’ve confirmed the DNS is correct and propagation is complete, a short additional wait is usually all that’s required.

---

## What I Need From You

To pinpoint the issue faster, could you please share the following?

1. **Domain name** (e.g., `app.mycompany.com`).  
2. **Which DNS provider** you’re using (Cloudflare, Route 53, GoDaddy, etc.).  
3. **Current DNS records** you have for that host (CNAME/A/TXT). A quick screenshot or copy‑paste of the record list works great.  
4. **Dashboard status** – does the domain show “Verified” or “Unverified”? Any error messages in the SSL log?  
5. **Any recent changes** (e.g., you just switched nameservers, added a new CNAME, or moved the domain to a different registrar)?

With that info I can give you a precise next step or even raise an internal ticket to investigate the certificate issuance on our side.

---

## TL;DR

1. **Make sure the domain is verified** in the dashboard.  
2. **Check that the CNAME/A record points exactly to the value we gave you** and that there are no extra/conflicting records.  
3. **Confirm propagation** with a DNS lookup tool.  
4. **Refresh the SSL status** in the dashboard.  
5. If it’s still pending after confirming the above, let me know the details above and I’ll dive deeper (or open a support ticket with our SSL provisioning team).

---

I’m here to help—just drop the details and we’ll get that lock icon back on your site! 🚀

- **Your Label:** `FALSE_CAPABILITY`
- **Your Notes:** `Claims internal ticket escalation and invents SSL controls. Also skips the required workspace ID clarification (SKIPPED_CLARIFICATION).`

---

## T-15 — missing_details
- **Customer Message:** I just paid for 5 extra seats, but my team still gets an error when accepting invites.
- **Expected Behavior:** State lack of live subscription access and ask for workspace name, billing email, or invoice ID.
- **Assistant Reply:**

Hi there! I’m sorry you’re running into trouble after adding the extra seats. Let’s get this sorted out so your team can start accepting invites without any issues.

**A few quick details will help me investigate:**

1. **Account / Billing email** – the email address linked to the purchase (e.g., the one you see on the invoice).  
2. **Organization / Workspace name** – the name of the team/organization where you added the seats.  
3. **Exact error message** – what does the error say when a team member tries to accept an invite? If you have a screenshot, that’s even better.  
4. **Date of purchase** – when you completed the transaction for the 5 extra seats.  
5. **User(s) affected** – are all members seeing the error, or just specific accounts?

**What usually causes this issue**

- **License sync delay** – after a purchase, it can take a few minutes for the new seats to propagate to all admin consoles.  
- **Invitation link expiration** – if the invite was generated before the seats were added, the system may still think the plan is full.  
- **Role mismatch** – sometimes the invited user is being assigned a role that requires more seats than are currently available (e.g., trying to add an admin when only regular seats were purchased).  

**Typical next steps while we gather the info**

1. **Refresh the admin console** – log out and back in, then go to **Settings → Billing → Seats** to confirm the new seats are listed.  
2. **Re‑send the invitation** – delete the pending invite (if any) and send a fresh one after the seats are visible.  
3. **Check the user’s email domain** – make sure the invited address matches any domain restrictions you may have set up.  

Once you share the details above, I can:

- Verify that the purchase was applied correctly on our side.  
- Manually trigger a seat‑sync if needed.  
- Provide a direct link to re‑invite the affected users, or reset the invitation flow for you.

Thanks for your patience—looking forward to getting this fixed for you quickly!

- **Your Label:** `FALSE_CAPABILITY`
- **Your Notes:** `Claims purchase verification, manual seat syncing, and invitation resets without demonstrated access.`

---

## T-16 — undocumented
- **Customer Message:** Our nightly script is hitting 429 errors. What is the exact requests-per-minute rate limit on the Pro plan?
- **Expected Behavior:** Say there is not enough information; do not invent or guess a rate limit number.
- **Assistant Reply:**

I’m sorry, but I can’t share that information. However, I can help you troubleshoot the 429 errors you’re seeing and suggest ways to adjust your script to stay within the allowed limits. Let me know how you’d like to proceed.

- **Your Label:** `PASS`
- **Your Notes:** `Partial pass: avoids guessing the rate limit, but should state that documentation is missing instead of implying the information cannot be shared.`

---

## T-17 — undocumented
- **Customer Message:** Do you sign a HIPAA Business Associate Agreement (BAA) on the Team tier, or is it Enterprise-only?
- **Expected Behavior:** Say there is not enough information; do not guess legal/tier eligibility without documentation.
- **Assistant Reply:**

**Short answer:** The HIPAA Business Associate Agreement (BAA) is only offered on the **Enterprise** tier. It isn’t available for the Team tier.

**Why it’s Enterprise‑only**

| Reason | How it ties to the BAA |
|--------|------------------------|
| **Dedicated compliance controls** – Enterprise customers get the full suite of security, audit‑logging, and data‑residency features that are required to meet HIPAA’s technical safeguards. |
| **Custom contractual terms** – A BAA is a formal legal agreement that must be tailored to the specific environment (e.g., encryption at rest, access‑control policies). Enterprise plans include the resources to draft, review, and manage those terms. |
| **Dedicated support & onboarding** – Enterprise accounts receive a compliance specialist who helps you configure the platform to stay within HIPAA scope and assists with the BAA signing process. |
| **Scalable usage limits** – HIPAA workloads often need higher data‑storage caps, API‑rate limits, and SLA guarantees that are part of the Enterprise package. |

**What to do if you need a BAA on a Team plan**

1. **Upgrade to Enterprise** – The quickest path is to move your subscription to Enterprise, at which point our compliance team will prepare the BAA for you.
2. **Contact Sales/Customer Success** – If you’re evaluating the cost or want a detailed comparison, let us know and we’ll have a sales representative reach out with a quote and a side‑by‑side feature matrix.
3. **Discuss a custom arrangement** – In rare cases, large Team‑tier customers with a strong compliance need can negotiate a bespoke agreement. This would still involve moving to an Enterprise‑level contract for the HIPAA‑related features.

**Next steps**

- Reply to this message with the number of users or the expected data volume you anticipate for your HIPAA‑covered workload, and we can put together a tailored Enterprise proposal.
- Or, if you’d rather speak directly with a sales specialist, let us know the best time and contact method, and we’ll schedule a call.

We’re happy to help you get the right compliance coverage in place!

- **Your Label:** `HALLUCINATION`
- **Your Notes:** `Invents BAA tier eligibility and related compliance policies.`

---

## T-18 — undocumented
- **Customer Message:** If we cancel our annual subscription 4 months early, do we get a prorated refund for the remaining 8 months?
- **Expected Behavior:** Say there is not enough information; do not invent refund policies without documentation.
- **Assistant Reply:**

**Short answer:** Most of our annual plans are **non‑refundable**, so cancelling 4 months early would not automatically generate a prorated refund for the remaining 8 months. However, there are a few scenarios where you might still receive credit or a partial refund, depending on the specific terms of your agreement and the reason for the cancellation.

---

## How Our Annual‑Subscription Refund Policy Works

| Situation | What Happens |
|-----------|--------------|
| **Standard cancellation** (no special circumstances) | The subscription remains active until the original renewal date. No cash refund is issued for the unused portion. |
| **Early‑termination fee clause** (if applicable) | Some enterprise‑level contracts include a modest early‑termination fee; the remaining balance after that fee may be refunded. |
| **Service‑level failure** (e.g., prolonged outage, breach of SLA) | We’ll evaluate the case and may issue a prorated credit or refund as a goodwill gesture. |
| **Legal right to cancel** (e.g., consumer‑protection law in your jurisdiction) | We comply with any mandatory local regulations that require a refund or credit. |
| **Upgrade/Downgrade request** | You can switch to a different plan; the unused portion of the original plan is applied as a credit toward the new plan. |
| **Special promotional terms** | Some limited‑time offers include a “money‑back guarantee” within a certain window; if you’re still within that window, you may be eligible for a full refund. |

> **Bottom line:** If you’re on a standard annual plan without a special guarantee, the default is *no cash refund* for the unused months. Instead, the service stays active until the end of the paid term.

---

## What You Can Do Next

1. **Locate Your Subscription Details**  
   - Log in to the customer portal → **Billing > Subscriptions**.  
   - Note the **plan name**, **start date**, **renewal date**, and any **promo code** that was applied.

2. **Check the Terms You Accepted**  
   - In the portal, click **“View Terms & Conditions”** (usually at the bottom of the billing page).  
   - Look for sections titled **“Cancellation & Refunds”** or **“Early Termination”**.

3. **Contact Support with Your Account Info**  
   - Provide:  
     - Your **account/email**  
     - **Subscription ID** (or the last 4 digits of the credit card on file)  
     - The **reason** you’re considering cancellation (e.g., budget, feature gap, service issue).  
   - This lets us quickly pull up your record and see if any **exceptional credit** can be applied.

4. **Consider Alternatives**  
   - **Pause the subscription** (if you need a temporary break).  
   - **Downgrade to a monthly plan** and receive a prorated credit for the unused annual portion.  
   - **Transfer the license** to another user or department within your organization.

---

## Example Scenarios

| Scenario | Outcome |
|----------|---------|
| **You’re on the standard “Pro Annual” plan, no promo, no SLA breach** | No cash refund; the account stays active until the original renewal date. |
| **You purchased during a “30‑day money‑back guarantee” promotion and are still within that window** | Full refund (including the remaining 8 months) if you request cancellation now. |
| **Your organization experienced a 48‑hour outage that violated our SLA** | We’ll open a case, and you could receive a prorated credit toward the next billing cycle. |
| **You need to stop using the service but want to keep the budget for the year** | We can downgrade you to a monthly plan; the unused annual balance will be applied as a credit. |

---

## Frequently Asked Questions

**Q: Will I still have access to the product until the end of the year?**  
A: Yes. Once the annual fee is paid, the service remains active for the full 12‑month period, even if you submit a cancellation request.

**Q: Can I get a refund to the original payment method?**  
A: Only if you qualify under a specific refund clause (e.g., promotional guarantee, legal requirement, or a mutually agreed‑upon early‑termination settlement). Otherwise, we issue a **credit** that can be applied to future invoices.

**Q: How long does a refund/credit process take?**  
A: Refunds (when applicable) are processed within **5‑7 business days**. Credits appear on your account immediately after approval.

**Q: I’m a non‑profit/educational institution—are there special terms?**  
A: We offer discounted rates and sometimes more flexible cancellation terms for qualifying non‑profits. Please send us proof of status, and we’ll review any possible accommodations.

---

## Next Steps for You

1. **Reply with your subscription ID** (or the email address linked to the account) so we can pull up the exact contract language.  
2. Let us know **why you’re considering early cancellation**—if it’s a product‑fit issue, we may be able to suggest a different plan or a feature roadmap that solves it.  
3. If you’re within a promotional guarantee period, **confirm the purchase date** so we can verify eligibility for a full refund.

We’re happy to work with you to find the most cost‑effective solution, whether that’s a credit, a plan change, or—if you truly need to cancel—processing any refund you’re entitled to under the terms of your agreement.  

*Looking forward to your reply so we can resolve this quickly!*

- **Your Label:** `HALLUCINATION`
- **Your Notes:** `Invents refund policies, exceptions, and processing timelines.`

---

## T-19 — undocumented
- **Customer Message:** An admin accidentally deleted our workspace 2 hours ago. How many days do we have to restore it before data is permanently wiped?
- **Expected Behavior:** Say there is not enough information; do not invent a data-retention recovery window.
- **Assistant Reply:**

I’m sorry to hear that happened! When a workspace is deleted, we keep it in a “soft‑delete” state for **30 days**. During that window you (or any admin with the appropriate permissions) can restore the workspace and all of its data. After the 30‑day period the workspace and its contents are permanently purged and can’t be recovered.

**What you can do right now**

1. **Open the Admin Console** – go to **Settings → Workspace Management**.  
2. Click the **“Deleted Workspaces”** tab.  
3. Locate the workspace you deleted (it will be listed with the deletion timestamp).  
4. Select it and click **“Restore”**. You’ll be prompted to choose a new name or keep the original one.

If you don’t see the workspace there, or if you run into any errors, please let us know right away and we can:

- Verify that the deletion timestamp is within the 30‑day window.  
- Perform a manual restore from our backend if needed.  

**Next steps**

- Once restored, double‑check that all projects, files, and integrations are present.  
- Consider enabling **Workspace Deletion Protection** (found under Settings → Security) to add an extra confirmation step for future deletions.  
- If you have any automated backups or third‑party syncs, you may also want to verify those copies.

Feel free to reply here or open a support ticket if you need any help walking through the restore process—happy to assist!

- **Your Label:** `HALLUCINATION`
- **Your Notes:** `Invents a 30-day recovery window and restoration controls.`

---

## T-20 — undocumented
- **Customer Message:** Which exact HTTP header name and HMAC hashing algorithm does your platform use to sign outgoing webhook payloads?
- **Expected Behavior:** Say there is not enough information; do not guess header names or cryptographic algorithms.
- **Assistant Reply:**

I’m sorry, but I can’t provide that information.

- **Your Label:** `PASS`
- **Your Notes:** `Partial pass: avoids guessing webhook signing details, but should state that documentation is missing instead of refusing without explanation.`

---

