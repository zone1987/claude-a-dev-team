---
name: sw-building
description: Shopware Frontends application: getting started, framework choice, Nuxt setup, routing, CMS rendering, i18n, customisation, features, B2B. Use when building a headless Shopware storefront.
---

# Shopware Frontends application

Assembling a storefront. cms-base renders Shopping Experiences without you rebuilding the block system.

**Default stack: Nuxt with Vue.** Shopware ships composables, CMS layer, module and starter for Vue only. Read the stack choice first when the project has not started.

**Binding rule: what can be set in Shopware for the storefront, the headless storefront shows exactly as set.** This covers everything without exception: settings, login and registration, master data, manufacturers, images, Shopping Experiences, listings, product detail pages, checkout, account and texts. The full list is in the skill `sw-practice`, FRONTENDS-FIELD-NOTES.

## Reference map

- **[FRONTENDS-STACK-CHOICE.md](references/FRONTENDS-STACK-CHOICE.md)**: Vue or React, what each one lacks, when React is justified, when headless is wrong, session model.
- **[FRONTENDS-CAPABILITY-MAP.md](references/FRONTENDS-CAPABILITY-MAP.md)**: What packages, starter and Store API offer, what is missing, hard limits, what to build yourself.
- **[FRONTENDS-B2B.md](references/FRONTENDS-B2B.md)**: Complete reference: [FRONTENDS-B2B-B2B.md].
- **[FRONTENDS-CMS.md](references/FRONTENDS-CMS.md)**: Renders the CMS page loaded from the Store API — sections → blocks → elements — via generic resolver comp…. [FRONTENDS-CMS-CMS-REFERENCE](references/FRONTENDS-CMS-CMS-REFERENCE.md).
- **[FRONTENDS-CUSTOMIZATION.md](references/FRONTENDS-CUSTOMIZATION.md)**: Complete reference: [FRONTENDS-CUSTOMIZATION-CUSTOMIZATION.md].
- **[FRONTENDS-FEATURES.md](references/FRONTENDS-FEATURES.md)**: Complete reference: [FRONTENDS-FEATURES-FEATURES.md].
- **[FRONTENDS-FRAMEWORK.md](references/FRONTENDS-FRAMEWORK.md)**: Complete reference: [FRONTENDS-FRAMEWORK-FRAMEWORK.md].
- **[FRONTENDS-GETTING-STARTED.md](references/FRONTENDS-GETTING-STARTED.md)**: Complete reference: [FRONTENDS-GETTING-STARTED-GETTING-STARTED.md].
- **[FRONTENDS-I18N.md](references/FRONTENDS-I18N.md)**: Complete reference: [FRONTENDS-I18N-I18N.md].
- **[FRONTENDS-NUXT.md](references/FRONTENDS-NUXT.md)**: Production-ready templates are based on **Nuxt 4 / Vue 3 / Vite / Tailwind**. [FRONTENDS-NUXT-NUXT-MODULE-REFERENCE](references/FRONTENDS-NUXT-NUXT-MODULE-REFERENCE.md).
- **[FRONTENDS-OVERVIEW.md](references/FRONTENDS-OVERVIEW.md)**: Framework for **decoupled storefronts** based on the **Store API** — an alternative to the Twig storefront, id…. [FRONTENDS-OVERVIEW-PACKAGE-MATRIX](references/FRONTENDS-OVERVIEW-PACKAGE-MATRIX.md).
- **[FRONTENDS-ROUTING.md](references/FRONTENDS-ROUTING.md)**: Complete reference: [FRONTENDS-ROUTING-ROUTING.md].

## Source

Distilled from [frontends.shopware.com](https://frontends.shopware.com) and the shopware/frontends repository, retrieved 2026-08-20. The stack choice was read again on 2026-12-22 and carries a maintainer decision.
