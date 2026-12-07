# MobCraft Launcher

Android launcher project for Minecraft: Java Edition.

## Current implementation

MobCraft Launcher uses the open-source [Amethyst-Android](https://github.com/AngelAuraMC/Amethyst-Android) project as its Minecraft runtime/launcher foundation. Amethyst is based on PojavLauncher and is licensed under LGPL-3.0.

The upstream source is fetched during the GitHub Actions build with its required Git submodules. This keeps the MobCraft repository small while preserving the original upstream history and license notices.

## Planned MobCraft work

- Custom MobCraft Launcher branding and Android identity.
- A redesigned launcher home screen.
- Version profiles for Minecraft 1.16.5, 1.21.11 and 26.3.
- Build APKs through GitHub Actions.

### Runtime compatibility note

The upstream Amethyst branch currently documents bundled OpenJDK mobile runtimes 8, 17 and 21. Minecraft 26.3 requires Java 25, so 26.3 must remain marked as **not yet verified** until a compatible Java 25 Android runtime is integrated and tested. Do not assume that a successful APK build means every game version can already launch.

## Build

1. Open the **Actions** tab.
2. Select **Build MobCraft Launcher APK**.
3. Run the workflow, or push a commit to the `main` branch.
4. Download the APK from the completed workflow run's **Artifacts** section.

The first build is a debug APK. It is not signed for Play Store distribution.

## Upstream

- Source: https://github.com/AngelAuraMC/Amethyst-Android
- Upstream branch: `v3_openjdk`
- License: LGPL-3.0

MobCraft Launcher is an independent project and is not affiliated with Mojang or Microsoft. A valid Minecraft Java Edition account and game entitlement may be required to play.
