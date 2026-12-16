# Install, start, update, and get help

BrailleBlaster is free. APH publishes it under the GPL3 licence, and [BrailleBlaster's source code is on GitHub](https://github.com/aphtech/brailleblaster). Get it only from APH's own download page.

**Tasks in this chapter**

- [Check the system requirements](#check-the-system-requirements)
- [Install BrailleBlaster](#install-brailleblaster)
- [Start BrailleBlaster on Windows](#start-brailleblaster-on-windows)
- [Update BrailleBlaster](#update-brailleblaster)
- [Get help and report a problem](#get-help-and-report-a-problem)

## Check the system requirements

1. Confirm your operating system. The installer packages need **Windows 10 or newer**, **macOS**, or **Ubuntu Linux 20.04 or later**.
2. Confirm the computer and the operating system are both **64-bit**.
3. Confirm you have at least **4 GB of RAM**. APH recommends 6 GB.
4. If you plan to use the zip archive and not an installer, make sure Java is installed. APH's requirements page says Java 15 or higher. The 3.3 command-line guide says Java 25 or later when you run BrailleBlaster with your own Java. Use Java 25 or later.

**Check:** your computer meets every line above. APH's current list is on [APH's system requirements page](https://www.brailleblaster.org/docs/systemRequirements.php).

**Watch out:** the same page lists "legacy" requirements for BrailleBlaster 1. They do not apply to 3.3. A high-resolution monitor works best, but it is not required.

## Install BrailleBlaster

**Also called:** download, installer, set up the program

1. Go to [the BrailleBlaster download page](https://www.brailleblaster.org/download.php).
2. Select **Visit the download site** and choose the installer for your operating system. Use the zip archive only if no installer suits you. It needs Java.
3. Run the installer and follow its prompts.
4. Start BrailleBlaster. See [Start BrailleBlaster on Windows](#start-brailleblaster-on-windows).

**Check:** BrailleBlaster opens, and **Help > About BrailleBlaster** shows the version you installed.

**Watch out:** read [the BrailleBlaster release notes on GitHub](https://github.com/aphtech/brailleblaster/releases) before you move a working setup to a new version.

**Related:** [Start BrailleBlaster on Windows](install-and-help.md#start-brailleblaster-on-windows), [Update BrailleBlaster](install-and-help.md#update-brailleblaster), [Get help and report a problem](install-and-help.md#get-help-and-report-a-problem), [Report a program error](proofreading.md#report-a-program-error)

## Start BrailleBlaster on Windows

**Also called:** launch, open the program, desktop icon, shortcut, Start menu

1. Open the Start menu and look for **BrailleBlaster** in the list of apps. Windows does not put an icon on the desktop automatically.
2. To keep it close, pin it to Start or to the taskbar.
3. To make a desktop shortcut yourself, set the shortcut's target to `%LOCALAPPDATA%\Microsoft\WindowsApps\brailleblaster.exe`.

**Check:** BrailleBlaster opens with a Print View.

**Watch out:** start BrailleBlaster normally **once** and accept the licence before you use `brailleblaster-cli`. Until then, command-line exports print a message and convert nothing.

**Related:** [Install BrailleBlaster](install-and-help.md#install-brailleblaster), [Update BrailleBlaster](install-and-help.md#update-brailleblaster), [Get help and report a problem](install-and-help.md#get-help-and-report-a-problem), [Report a program error](proofreading.md#report-a-program-error)

## Update BrailleBlaster

**Also called:** new version, upgrade, check for updates

1. Save and close your work.
2. Go to **Help > Check For Updates**. It tells you whether a newer version is available.
3. If one is, read [the BrailleBlaster release notes on GitHub](https://github.com/aphtech/brailleblaster/releases), then install it from [the BrailleBlaster download page](https://www.brailleblaster.org/download.php).
4. Open a recent document and check it opens and your page settings are as you left them.

**Check:** **Help > About BrailleBlaster** shows the new version.

**Watch out:** if documents will not open after an update but the previous version worked, an update conflict is the likely cause. Tell APH. **Help > Reset BB** can clear it, but it deletes all user data, including translation changes, page settings and font size. Use it only if an APH employee tells you to.

**Related:** [Install BrailleBlaster](install-and-help.md#install-brailleblaster), [Start BrailleBlaster on Windows](install-and-help.md#start-brailleblaster-on-windows), [Get help and report a problem](install-and-help.md#get-help-and-report-a-problem), [Report a program error](proofreading.md#report-a-program-error)

## Get help and report a problem

**Also called:** support, FAQ, feedback, contact APH, bug, crash, user guide

1. Press `F1` (**Help > BrailleBlaster User Guide**). The guide opens in your browser from a copy installed with BrailleBlaster, so it works offline. The latest version is [the online BrailleBlaster 3.3 User Guide](https://aphtech.github.io/brailleblaster-docs/).
2. For quick answers, read [the BrailleBlaster FAQ](https://www.brailleblaster.org/faq.php).
3. If an exception pop-up appears, select **Send Report**. See [Report a program error](proofreading.md#report-a-program-error).
4. For other problems, open **Help > View Log** to view or save the error log. Note your version from **Help > About BrailleBlaster**. Give both to APH support.
5. To ask a question or give feedback, use [the BrailleBlaster Feedback page](https://www.brailleblaster.org/feedback.php), or [APH's BrailleBlaster mailing list](https://www.freelists.org/list/aphbrailleblaster).
6. For an embosser problem, include the embosser model and a description of what goes wrong.

**Check:** you have your version number and, if it helps, a saved log ready to send.

**Watch out:** a log or file you send may hold student information. Check it first, and send a test file with no student content where you can.

Sources: the APH BrailleBlaster website (Download, System Requirements and FAQ pages) and the 3.3 User Guide.

**Related:** [Install BrailleBlaster](install-and-help.md#install-brailleblaster), [Start BrailleBlaster on Windows](install-and-help.md#start-brailleblaster-on-windows), [Update BrailleBlaster](install-and-help.md#update-brailleblaster), [Report a program error](proofreading.md#report-a-program-error)

Report a problem with this page: [open a GitHub issue form for this page](https://github.com/mrhunsaker/BrailleBlaster_Manual/issues/new?title=Problem%20on%20page%3A%20Install%2C%20start%2C%20update%2C%20and%20get%20help&body=Page%3A%20install-and-help.md%0ATask%20or%20section%3A%0ABrailleBlaster%20version%20%28Help%20%3E%20About%29%3A%0AWhat%20I%20expected%3A%0AWhat%20happened%3A%0A%0ADo%20not%20include%20student%20information.). It opens outside this manual. Do not put student information in it.
