#
# SPDX-FileCopyrightText: The Resurrected Remix Project
# SPDX-License-Identifier: Apache-2.0
#

# Resurrected Remix themes for Remixer: fonts, Looks, charging animations,
# signal/Wi-Fi icons, navbar styles and QS header images. VoltageOS keeps its
# own boot animation, UDFPS set, default wallpaper and accent.

$(call inherit-product, vendor/voltage/themes/rr/fonts/fonts.mk)

PRODUCT_PACKAGES += \
    OmniStyle \
    RRWallpapers

# Remix Looks
PRODUCT_PACKAGES += \
    rr_look_crimson_classic \
    rr_look_glass \
    rr_look_mono \
    rr_look_neon_night

# Charging animations
PRODUCT_PACKAGES += \
    MotoChargingAnimationOverlay \
    NothingChargingAnimationOverlay

# Signal and Wi-Fi icon styles
PRODUCT_PACKAGES += \
    AuroraSignalOverlay \
    AuroraWiFiOverlay \
    BentoSignalOverlay \
    BentoWiFiOverlay \
    BlueprintSignalOverlay \
    BlueprintWiFiOverlay \
    CircleSignalOverlay \
    ClassicSignalOverlay \
    ClassicWiFiOverlay \
    CometSignalOverlay \
    CometWiFiOverlay \
    CrystalSignalOverlay \
    CrystalWiFiOverlay \
    DuoSignalOverlay \
    DuoWiFiOverlay \
    GlassSignalOverlay \
    GlassWiFiOverlay \
    HollowSignalOverlay \
    HollowWiFiOverlay \
    LandscapeSignalOverlay \
    LandscapeWiFiOverlay \
    LineDotSignalOverlay \
    LineDotWiFiOverlay \
    LinearSignalOverlay \
    LinearWiFiOverlay \
    NeonSignalOverlay \
    NeonWiFiOverlay \
    OdinSignalOverlay \
    OdinWiFiOverlay \
    OrbitSignalOverlay \
    OrbitWiFiOverlay \
    PlumpySignalOverlay \
    PlumpyWiFiOverlay \
    PulseSignalOverlay \
    PulseWiFiOverlay \
    RemixSignalOverlay \
    RemixWiFiOverlay \
    RetroSignalOverlay \
    RetroWiFiOverlay \
    RomanSignalOverlay \
    RoundSignalOverlay \
    RoundWiFiOverlay \
    SeaSignalOverlay \
    SeaWiFiOverlay \
    ShapesSignalOverlay \
    ShapesWiFiOverlay \
    SleekSignalOverlay \
    SoftSignalOverlay \
    SoftWiFiOverlay \
    StrokeSignalOverlay \
    StrokeWiFiOverlay \
    WavySignalOverlay \
    WavyWiFiOverlay

# Navigation bar icon styles, for Launcher3's taskbar
PRODUCT_PACKAGES += \
    NavbarAndroidOverlay \
    NavbarAsusOverlay \
    NavbarAuroraOverlay \
    NavbarDoraOverlay \
    NavbarGradiconOverlay \
    NavbarMotoModernOverlay \
    NavbarMotoOverlay \
    NavbarNexusOverlay \
    NavbarOldOverlay \
    NavbarOnePlusOverlay \
    NavbarOneUiOverlay \
    NavbarPixelHolaOverlay \
    NavbarPlumpyOverlay \
    NavbarRemixOverlay \
    NavbarRRLogoOverlay \
    NavbarSammyOverlay \
    NavbarTecnoCamonOverlay \
    NavbarXperiaOverlay
