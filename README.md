> [!WARNING]
> **Deprecated / Replaced by [Grocery Hub (`FaserF/ha-grocery-deals`)](https://github.com/FaserF/ha-grocery-deals)**
>
> All standalone supermarket integrations (`ha-aldi`, `ha-edeka`, `ha-lidl`, `ha-norma`, `ha-penny`, `ha-rewe`) are being consolidated into **[FaserF/ha-grocery-deals](https://github.com/FaserF/ha-grocery-deals)** (Grocery Hub).
> Future bug fixes, API updates, and new features will be implemented **exclusively** in Grocery Hub. Please migrate to `FaserF/ha-grocery-deals` and open new issues or feature requests there.

<!-- readme:header-start -->
<!-- ha-marketplace:exclude-start -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=03a9f4&height=200&section=header&text=PENNY&fontSize=44&fontColor=ffffff&fontAlignY=40&desc=Home%20Assistant%20integration%20for%20PENNY%20Deutschland%3A%20track%20digital%20receipts%20%28eBons%29%20with%20P...&descAlignY=68&descSize=18" alt="PENNY Banner" width="100%">
</p>
<!-- ha-marketplace:exclude-end -->

# PENNY

<!-- ha-marketplace:exclude-start -->
[![CI](https://github.com/FaserF/ha-penny/actions/workflows/ci.yml/badge.svg)](https://github.com/FaserF/ha-penny/actions/workflows/ci.yml)
[![Downloads (Current release)](https://img.shields.io/github/downloads/FaserF/ha-penny/latest/penny.zip?label=Downloads%20(Current%20release)&style=flat-square)](https://github.com/FaserF/ha-penny/releases)
[![GitHub Release](https://img.shields.io/github/v/release/FaserF/ha-penny?style=flat-square)](https://github.com/FaserF/ha-penny/releases)
[![License](https://img.shields.io/github/license/FaserF/ha-penny.svg?style=flat-square)](LICENSE)
[![Home Assistant Marketplace (fka HACS)](https://img.shields.io/badge/HA-Marketplace-blue.svg?style=flat-square)](https://my.home-assistant.io/redirect/marketplace_repository/?repository=FaserF/ha-penny&category=integration)
[![Add to Home Assistant](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=penny)
[![Documentation](https://img.shields.io/badge/docs-Astro_Starlight-blue.svg?style=flat-square)](https://faserf.github.io/ha-penny/)
<!-- ha-marketplace:exclude-end -->

Home Assistant integration for PENNY Deutschland: track digital receipts (eBons) with PDF item breakdown, loyalty points, store opening hours, and direct links to current & upcoming weekly brochures.

## 🧭 Quick Links

| | | | |
| :--- | :--- | :--- | :--- |
| [📖 Docs](https://faserf.github.io/ha-penny/) | [✨ Features](#-features) | [📦 Installation](#-installation) | [🐛 Issues](https://github.com/FaserF/ha-penny/issues) |
| [🏠 All HA Projects](https://fabiseitz.de/ha) | [🤝 Contributing](#-contributing) | [❤️ Support](#-support-this-project) | [📄 License](#-license) |
<!-- readme:header-end -->

<!-- readme:docs-start -->
## 📖 Documentation & Guides

> Browse the interactive documentation UI at **[https://faserf.github.io/ha-penny/](https://faserf.github.io/ha-penny/)** — featuring full-text search, dark/light mode, configuration guides, and FAQ.

[🛡️ Security](https://faserf.github.io/ha-penny/security/)
<!-- readme:docs-end -->

<!-- readme:custom-start -->
<div align="center">
  <h1>PENNY (for Home Assistant) 🛒</h1>
  <p><strong>A secure, robust Home Assistant integration for PENNY Germany. Fetches purchase history, digital receipts (eBons) and loyalty points with automatic PDF item parsing.</strong></p>

<!-- ha-marketplace:exclude-start -->
<!-- ha-marketplace:exclude-end -->
</div>

---

### 🛒 Supermarket Family & Deals Hub

Check out our full collection of Home Assistant supermarket integrations and the multi-store aggregator:

| Repository | Description |
| :--- | :--- |
| 🏷️ [**Grocery Deals (ha-grocery-deals)**](https://github.com/FaserF/ha-grocery-deals) | **Smart multi-store price comparison hub** |
| 🔴 [**ha-rewe**](https://github.com/FaserF/ha-rewe) | REWE weekly offers, bonus points & discounts |
| 🟡 [**ha-edeka**](https://github.com/FaserF/ha-edeka) | EDEKA weekly offers, discounts & PAYBACK card |
| 🔵 [**ha-lidl**](https://github.com/FaserF/ha-lidl) | Lidl Plus weekly offers, coupons & digital receipts |
| ⚪ [**ha-aldi**](https://github.com/FaserF/ha-aldi) | ALDI Süd & ALDI Nord weekly flyers & brochures |
| 🔴 [**ha-norma**](https://github.com/FaserF/ha-norma) | Norma weekly store discounts & flyer offers |

---

## ✨ Features

- **🏪 Store & Leaflet Discovery (100% Pure REST API)**:
  - **Market Selector**: Search and select any of the 2,120 PENNY stores in Germany via the official `.rest/market` REST endpoint.
  - **Weekly Leaflet & Preview Links**: Exposes direct URLs to the current and upcoming weekly digital brochures (Blätterkatalog).
  - **Store Status & Opening Hours**: Live opening hours, address, and market features.
  - **Dynamic Device Visit URL**: Home Assistant "Visit Device" action links straight to your store's brochure.
  - **Guest / No-Login Mode**: Full store search and brochure links without needing a PENNY account.

- **🧾 Digital Receipts (eBons) Tracking (Official Keycloak OIDC & REST API)**:
  - **eBons Count**: Displays total number of stored digital receipts with detailed metadata (date, total amount, store, status).
  - **Last Receipt**: Total amount of the latest receipt in EUR.
  - **PDF Item Breakdown**: Automatically downloads and parses the latest receipt PDF without OCR, extracting:
    - Purchased item names, quantities, unit prices, and final prices.
    - Deposit (Pfand) recognition.
    - App-price discounts and total savings.
    - Tax breakdown (7% / 19% gross & net).
    - Store details, cashier ID, and receipt number.
  - **Last Receipt Savings**: Total EUR saved on the latest purchase.
  - **Loyalty Points (Treuepunkte)**: Tracks loyalty points earned on the latest receipt.
- **🔍 Custom Receipt Item Filters**:
  - Automatically match specific items in your latest purchase (e.g. `Pepsi`, `Butter`, `Pfand`) and extract their price.
- **📨 eBon Subscription Status**:
  - Binary sensor reflecting your digital receipt opt-in status (`isSubscribed`).
- **🛡️ Rate-Limiting & Anti-Ban Protections**:
  - Domain-wide concurrency lock.
  - Random jitter delay.
  - HA persistent storage cache (restart-resistant).
  - Exponential backoff on rate limits.
- **🎛️ Manual Force Update**:
  - Force Update button entity to trigger an on-demand API refresh.
- **🔍 Diagnostic Downloads**:
  - Full support for Home Assistant UI Diagnostics with tokens and customer IDs automatically redacted.

---

## ℹ️ Architecture & Limitations (Why No Weekly Offer Items?)

> [!NOTE]
> **No Web Scraping Policy & Official API Boundaries:**
>
> - **Digital Receipts & Account Data:** PENNY provides official, authenticated REST APIs (`api.penny.de`) for eBons, customer accounts, and loyalty points.
> - **Store Catalog:** PENNY provides an official public REST API (`.rest/market`) for all store metadata and brochure links.
> - **Weekly Offer Product Lists:** Unlike REWE (`ha-rewe`) and Lidl (`ha-lidl`), **PENNY does not operate a public REST API providing individual weekly offer product items**. In both the official PENNY mobile app and website, weekly flyers are rendered exclusively through an embedded third-party reader (Blätterkatalog). To maintain high reliability and adhere to a strict **API-only (no web scraping)** design, this integration does not parse third-party brochure markup into individual item sensors.
> - **Multi-Store Aggregators:** Because individual weekly offer items cannot be obtained via an official REST API, PENNY is **not included in `ha-grocery-deals`** weekly price comparisons. For PENNY weekly offers, use the direct digital brochure link provided by the `Weekly Leaflet` sensor.

---

## 🔌 Recommended Hardware & Ecosystem Links

| Device / Service | Integration Use Case | Link |
| :--- | :--- | :--- |
| **Home Assistant Green & Offizielle Smart-Home-Hardware** | Empfohlene Hardware-Basis für lokale Home Assistant Integrationen | [Offizielle Geräte-Seite →](https://fabiseitz.de/go/ha-hardware) |
| **Home Assistant Connect ZBT-1 (Zigbee / Thread)** | Lokales Zigbee2MQTT, ZHA & Matter-over-Thread Funknetz | [Offizielle Geräte-Seite →](https://fabiseitz.de/go/ha-zigbee) |

---

## ⚙️ Configuration

1. In Home Assistant, go to **Settings > Devices & Services**.
2. Click **Add Integration** and search for **PENNY**.
3. Open the displayed login URL in your browser and log in to your PENNY account.
4. Copy the URL from your browser's address bar after login and paste it into the setup step.

---

## 🛠️ Options Flow

- **Update Interval**: Adjust polling interval (1–24 hours).
- **Receipt Item Filters**: Add custom keywords to track specific products in your receipts.
- **Re-authenticate**: Refresh or re-link your PENNY account at any time.
<!-- readme:custom-end -->

<!-- readme:install-start -->
<!-- ha-marketplace:exclude-start -->
## 📦 Installation

### Home Assistant Marketplace (fka HACS) (Recommended)

1. Open **Home Assistant Marketplace** (or **HACS**) in Home Assistant.
2. Search for **ha-penny** (or add `https://github.com/FaserF/ha-penny` as a custom repository).
3. Download the integration and restart Home Assistant.
4. Add the integration via **Settings → Devices & Services → Add Integration** (`penny`).

> 💡 **Browse all FaserF Home Assistant integrations & add-ons:** [https://fabiseitz.de/ha](https://fabiseitz.de/ha)

<!-- ha-marketplace:exclude-end -->
<!-- readme:install-end -->

<!-- readme:support-start -->
## ❤️ Support This Project

> I maintain this project in my **free time** — bug hunting, new features, and testing on real hardware. Every donation helps keep open-source projects independent and 100% free.

<div align="center">

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor%20on-GitHub-%23EA4AAA?style=for-the-badge&logo=github-sponsors&logoColor=white)](https://github.com/sponsors/FaserF)&nbsp;&nbsp;
[![PayPal](https://img.shields.io/badge/Donate%20via-PayPal-%2300457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/FaserF)

</div>

More sponsorship options: [https://github.com/sponsors/FaserF](https://github.com/sponsors/FaserF)
<!-- readme:support-end -->

<!-- readme:footer-start -->
## 🤖 Autonomous Agent Commands

Interact with `faserf-hermes-agent[bot]` in issues and pull requests:

- `@faserf-hermes-agent review` — Request an on-demand automated code review.
- `@faserf-hermes-agent resolve` — Request autonomous investigation and bugfix PR generation.
- `@faserf-hermes-agent help` — Display supported commands and capabilities.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome via the [issues page](https://github.com/FaserF/ha-penny/issues).

## 📄 License

Distributed under the [MIT License](LICENSE).
<!-- readme:footer-end -->
