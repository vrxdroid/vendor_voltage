# Copyright (C) 2021 The Proton AOSP Project
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

LOCAL_PATH := vendor/voltage/fonts

# Copy font files
include vendor/voltage/fonts/font_files.mk
-include vendor/voltage/fonts/extra/extra.mk

# Register custom fonts; RR's list (themes/rr/fonts) is merged in and installed in its place
PRODUCT_PACKAGES += \
    fonts_customization_rr.xml

# Overlays for UI font styles
PRODUCT_PACKAGES += \
    FontDosisOverlay \
    FontFluidSansOverlay \
    FontManropeOverlay \
    FontHarmonyOSSansOverlay \
    FontInterOverlay \
    FontRecursiveCasualOverlay \
    FontRecursiveLinearOverlay \
    FontOppoSansOverlay \
    FontLinotteOverlay \
    FontFucekOverlay \
    FontGoogleSansOverlay \
    FontGoogleSansFlexOverlay \
    FontRookeryOverlay \
    FontOnePlusSansOverlay \
    FontSanFranciscoDisplayProSourceOverlay
