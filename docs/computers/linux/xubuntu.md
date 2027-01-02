# Xubuntu

Xubuntu is an official Ubuntu flavour that uses the Xfce desktop environment
instead of Ubuntu's default GNOME desktop. It combines the Ubuntu operating
system, Linux kernel, package repositories and hardware support with a
lightweight, traditional graphical desktop.

## What makes Xubuntu different?

Xubuntu uses three main building blocks:

- **Ubuntu:** the Linux distribution foundation, including system utilities,
  software repositories, package management and security updates.
- **Linux kernel:** manages hardware, memory, processes, devices and access to
  system resources.
- **Xfce:** the desktop environment, providing the panels, menus, windows,
  settings and file manager.

Compared with standard Ubuntu, Xubuntu generally has lower desktop resource
requirements and a more traditional desktop layout. It can be a good choice
for older computers, virtual machines, development environments and users who
prefer a configurable desktop.

## Xubuntu compared with Ubuntu

| Feature | Ubuntu | Xubuntu |
| --- | --- | --- |
| Default desktop | GNOME | Xfce |
| Desktop resource use | Generally higher | Generally lower |
| Desktop layout | Modern GNOME workflow | Traditional panels and menus |
| Customisation | Good | Extensive |
| Package management | APT | APT |
| Software repositories | Ubuntu repositories | Ubuntu repositories |

Xubuntu is an official Ubuntu flavour, not a separate Linux family. Ubuntu
applications and packages are generally available, although some desktop
applications and defaults differ.

## Boot Xubuntu from a USB stick on a Windows PC

You can start Xubuntu from a USB stick without installing it or changing the
Windows installation. This is useful for trying Linux, checking hardware
compatibility or using a temporary Linux environment.

These instructions apply to most Windows 10 and Windows 11 PCs. The exact
firmware menus and boot keys vary by manufacturer, so the procedure is not
identical on every computer.

### What you need

- A USB flash drive with at least 8 GB of capacity (16 GB or more is
  recommended).
- A Windows PC on which you are allowed to create bootable media.
- An internet connection.
- A backup of anything important on the USB drive. **Creating the installer
  erases the entire USB drive.**

### 1. Download the Xubuntu ISO

1. Open the [official Xubuntu download page](https://xubuntu.org/download/).
2. Download the current supported 64-bit desktop ISO image.
3. Save the `.iso` file somewhere easy to find, such as your Downloads folder.

Use the official Xubuntu download site rather than an unofficial repackaged
image.

### 2. Create a bootable USB with Rufus

1. Visit the [official Rufus website](https://rufus.ie/) and download Rufus.
   The portable version can be run without a conventional installation.
2. Insert the USB flash drive.
3. Start Rufus. Only approve the Windows permission prompt if you obtained
   Rufus from its official website.
4. Under **Device**, carefully select the USB drive you intend to erase.
5. Under **Boot selection**, choose **Disk or ISO image**, click **SELECT**,
   and choose the Xubuntu ISO.
6. Leave the suggested settings in place unless you have a specific reason to
   change them. Rufus normally selects suitable settings for modern UEFI PCs.
7. Click **START**. If Rufus asks whether to write in ISO Image mode or DD
   Image mode, use its recommended option.
8. Confirm the warning that the USB drive will be erased, then wait until
   Rufus reports that the operation is complete.
9. Safely eject the USB drive.

### 3. Open the one-time boot menu

1. Leave the USB drive connected.
2. Shut down the PC completely.
3. Turn it on and immediately tap the manufacturer's boot-menu key
   repeatedly. Common keys include:

   | Manufacturer | Common one-time boot-menu key |
   | --- | --- |
   | Dell | `F12` |
   | HP | `F9` (sometimes `Esc`, then `F9`) |
   | Lenovo | `F12` (some models use the Novo button) |
   | ASUS | `Esc` (some models use `F8`) |
   | Acer | `F12` (may need to be enabled in firmware setup) |
   | MSI | `F11` |
   | Microsoft Surface | Hold **Volume Down** while pressing Power |

   These are common defaults, not guarantees. Check the PC manufacturer's
   support instructions if the menu does not appear. Some keyboards require
   `Fn` together with an F-key.

4. In the boot menu, select the USB device. If two entries are shown, choose
   the entry labelled **UEFI: <USB name>** on a modern UEFI computer.
5. If Windows starts instead, shut down and try again. Confirm that the USB
   installer was created successfully and select the USB entry explicitly.

### 4. Try Xubuntu without installing it

When the Xubuntu startup menu appears, choose **Try or Install Xubuntu** (the
wording can vary by release). If the next screen offers a choice, select
**Try Xubuntu**.

Xubuntu will run from the USB drive and the PC's memory. You can explore the
desktop, connect to Wi-Fi, test sound and check basic hardware compatibility.
Performance may be slower than an installed system because the USB drive is
being used as the system disk.

**Do not choose an install option** unless you intend to install Xubuntu.
Installing alongside or instead of Windows changes the computer's storage
and requires separate planning and backups.

### 5. Finish and return to Windows

1. Save any files created during the live session somewhere other than the
   live USB, unless you have deliberately configured persistent storage.
2. Use Xubuntu's menu to shut down or restart.
3. Remove the USB drive when the computer has powered off, or when prompted
   during shutdown.
4. Start the PC normally. It should boot Windows from its internal drive.

The standard live session does not install Xubuntu or intentionally modify
the Windows installation. Be careful not to launch the installer or use disk
partitioning tools if your goal is only to try Xubuntu.

### Troubleshooting

- **The USB drive is missing from the boot menu:** Try another USB port,
  preferably one directly on the PC rather than a hub. Recreate the USB with
  Rufus and check the manufacturer's boot-menu instructions.
- **The PC skips the USB and starts Windows:** Open the one-time boot menu
  again and select the USB entry. Do not change the permanent boot order
  unless you understand the consequences.
- **Secure Boot warning or startup failure:** Official Ubuntu-based images
  are generally designed for Secure Boot on supported UEFI systems. First
  verify that you downloaded an official ISO and recreate the USB. Do not
  disable Secure Boot as a routine first step. If a specific machine still
  refuses to boot, consult its manufacturer and the Xubuntu release
  documentation before changing firmware security settings. Restore any
  firmware setting you temporarily changed.
- **No boot-menu key works:** Windows also provides an advanced restart path:
  open **Settings → System → Recovery → Advanced startup → Restart now**.
  Then choose **Use a device** (if offered) and select the USB device. The
  available options depend on the PC's firmware.

### Important limitations

- This is a live session, not a persistent portable installation. Changes
  and files stored only in the live session are normally lost at shutdown.
- Booting from USB depends on the PC firmware allowing external boot. Some
  work or school computers restrict it through administrator or firmware
  policies; do not bypass an organisation's security controls.
- The USB installer is not a Windows application. It boots the computer
  before Windows starts.
- The same installer can be used on other compatible 64-bit PCs, but hardware
  support and boot settings can differ.

## Xubuntu and Linux development

Because Xubuntu is based on Ubuntu, it uses the APT package manager and can
run many of the same Linux development tools. For example:

```bash
sudo apt update
sudo apt install git
```

Container runtimes such as Docker and Podman can also be installed on a
properly configured Xubuntu system. As with other conventional Linux
distributions, containers use Linux kernel facilities provided by the host.
