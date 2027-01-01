# Browser & Store Submission Kits — peptidoscolombia.co

All kits built and verified offline. Every asset follows the lab-neutral guardrail (no dosing, no medical claims, no GLP-1/drug names).

Disclaimer included in all assets: "For laboratory research use only. Not medical advice."

---

## 1. GitLab Mirror (Tool A)
- **Account**: `nbkdevs`
- **Repo name**: `vial-aliquot-planner`
- **Source folder**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/vial-aliquot-planner`
- **Description**: Offline laboratory vial reconstitution, micro-aliquot splitting, and serial dilution planner.
- **Target link (in README)**: [documented research peptides in Colombia](https://www.peptidoscolombia.co/)

## 2. Bitbucket Mirror (Tool B)
- **Account**: `nbkdevs`
- **Repo name**: `lyophilized-stability-desk`
- **Source folder**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/lyophilized-stability-desk`
- **Description**: Offline laboratory 2-8 C reagent stability estimator and thermal excursion checker.
- **Target link (in README)**: [Péptidos Colombia](https://www.peptidoscolombia.co/)

## 3. Codeberg Mirror (Tool C)
- **Account**: `nbkdevs` (sign in via GitLab OAuth)
- **Repo name**: `coa-purity-auditor`
- **Source folder**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/coa-purity-auditor`
- **Description**: Offline laboratory COA HPLC purity, MS mass-error (Da/ppm), and net-content auditor.
- **Target link (in README)**: [Péptidos Colombia's certificates of analysis](https://www.peptidoscolombia.co/lab-tests-coa-results/)

## 4. Packagist (Tool D)
- **Account**: `nbkdevs`
- **GitHub repo to submit**: `https://github.com/nbkdevs/vial-lot-budgeter` (tagged `v1.0.0`)
- **Package name**: `peptidoscolombia/vial-lot-budgeter`
- **Expected URL**: `https://packagist.org/packages/peptidoscolombia/vial-lot-budgeter`
- **Homepage / Target link**: `https://www.peptidoscolombia.co/bulk-discounts/` (anchor: `Péptidos Colombia's bulk ordering information`)

## 5. SourceForge (Tool D)
- **Project name**: `Vial Lot Budgeter`
- **Unix name / slug**: `vial-lot-budgeter`
- **Release zip**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/browser-kits/vial-lot-budgeter-1.0.0.zip`
- **README file**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/browser-kits/README-sourceforge.md`
- **Homepage URL**: `https://www.peptidoscolombia.co/bulk-discounts/`
- **Summary**: Offline laboratory vial procurement & tiered volume discount calculator (15% at 5+, 20% at 10+).

## 6. VS Code Marketplace (Tool C)
- **Publisher**: `nbkdevs`
- **VSIX file**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/browser-kits/coa-purity-auditor-1.0.0.vsix`
- **Expected URL**: `https://marketplace.visualstudio.com/items?itemName=nbkdevs.coa-purity-auditor`
- **Target link (homepage & README)**: `https://www.peptidoscolombia.co/lab-tests-coa-results/` (anchor: `published peptide certificates of analysis`)

## 7. Open VSX (Tool C — On Hold)
- **Status**: On Hold (namespace `nbkdevs` unverified).
- **VSIX file**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/browser-kits/coa-purity-auditor-1.0.0.vsix`

## 8. Firefox Add-ons / AMO (Tool B)
- **Account**: `nbkdevs` (Sign in with Google)
- **Package zip**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/browser-kits/firefox-ext.zip`
- **Name** (no "peptide"): `Lab Cold-Storage Desk`
- **Slug** (<=30 chars): `lab-cold-storage-desk` (21 chars)
- **Gecko ID**: `lab-cold-storage-desk@peptidoscolombia.co`
- **Homepage URL**: `https://www.peptidoscolombia.co/`
- **Support URL**: `https://www.peptidoscolombia.co/`
- **Privacy URL**: leave blank
- **Summary** (no site mention): Offline laboratory 2-8 C reagent stability estimator and thermal excursion calculator.
- **Description** (no site mention): Estimate baseline storage windows across -80 C, -20 C, 2-8 C, and ambient bench temperatures for lyophilized and reconstituted laboratory reagents. Computes cumulative degree-hours above 8 C and flags thermal excursion severity. Runs 100% offline with zero permissions and no data collection. For laboratory research use only. Not medical advice.
- **Screenshot (1280x800)**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/firefox-screenshot-1280x800.png`

## 9. Microsoft Edge Add-ons (Tool D)
- **Account**: Microsoft Partner Center (`nbkdevs`)
- **Package zip**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/browser-kits/edge-ext.zip`
- **Name** (no "peptide"): `Lab Vial Lot Budgeter`
- **Short description** (<=132 chars, no site mention): `Offline lab procurement calculator for multi-vial tiered discounts, cost per mg, and aliquot budgeting.` (103 chars)
- **Full description** (no site mention): Calculate multi-vial laboratory study procurement budgets offline with automatic volume tiers (1-4 vials list price, 5-9 vials -15%, 10+ vials -20%). Computes net study total, savings, effective price per vial, cost per mg, and cost per aliquot. Runs completely offline with zero permissions. For laboratory research use only. Not medical advice.
- **Privacy policy URL** (REQUIRED — Edge exposes this publicly): `https://www.peptidoscolombia.co/privacy-policy/`
- **Website URL**: `https://www.peptidoscolombia.co/bulk-discounts/`
- **Logo (300x300)**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/edge-logo-300x300.png`
- **Small promo tile (440x280)**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/edge-tile-440x280.png`
- **Screenshot (1280x800)**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/edge-screenshot-1280x800.png`
- **Certification notes**: Click the toolbar icon to open the popup. Enter Vials = 10, Unit Price = 120, Mass/Vial = 10, Aliquots/Vial = 10. Confirm Tier Discount shows 20%, Net Total shows 960.00, Savings shows 240.00, and Cost/mg shows 9.60. Works completely offline with no permissions or network requests.

## 10. Amazon Appstore — 11 Locales (Tool B Flutter App)
- **Account**: `nbkdevs@gmail.com`
- **Signed ARM-only APK**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/browser-kits/cold-storage-lab-desk-amazon.apk`
- **Package ID**: `com.peptidoscolombia.cold_storage_lab_desk`
- **Title** (no "peptide", <=30 chars): `Lab Cold-Storage Desk` (21 chars)
- **Short description** (<=80 chars, NO URL): `Offline 2-8 C reagent stability estimator and thermal excursion evaluator.` (74 chars)
- **Long description** (NO URL): Lab Cold-Storage Desk is an offline laboratory utility for estimating baseline storage windows (-80 C, -20 C, 2-8 C, and ambient) for lyophilized and reconstituted research reagents. Enter a thermal excursion duration and peak temperature above 8 C to calculate cumulative degree-hours, adjusted stability window, and excursion status (NORMAL, CAUTION, or REVIEW_REQUIRED). Runs 100% offline with no ads, no tracking, and no special permissions. For laboratory research use only. Not medical advice.
- **Website / Support URL field**: `https://www.peptidoscolombia.co/`
- **Privacy Policy URL field**: `https://www.peptidoscolombia.co/privacy-policy/`
- **Icon (512x512)**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/amazon-icon-512x512.png`
- **Feature graphic (1024x500)**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/amazon-feature-1024x500.png`
- **Phone screenshot (1080x1920)**: `/workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/amazon-phone-1080x1920.png`
- **Note**: One live ASIN populates all 11 Amazon locale rows (`.com`, `.co.uk`, `.de`, `.fr`, `.es`, `.it`, `.co.jp`, `.ca`, `.com.br`, `.com.mx`, `.com.au`).

## 11. Product Hunt (Tool A)
- **Name**: `Vial Aliquot Planner`
- **Tagline** (<=60 chars): `Offline lab reconstitution, aliquot & dilution planner` (54 chars)
- **URL**: `https://www.peptidoscolombia.co/`
- **Description**: Open-source Node.js, Python, and Go utility for laboratory teams to compute stock concentrations, split reconstituted vials into equal micro-aliquots with dead-volume allowance, and generate multi-step serial dilution tables offline. For laboratory research use only. Not medical advice.

## 12. Indie Hackers (Tool A)
See /workspace/softrank/peptides-bulk/peptidoscolombia.co/browser-kits/indie-hackers.md for all listing fields.

- Product name: Vial Aliquot Planner
- Tagline: Plan laboratory stock solutions, aliquots and serial dilutions
- Website: https://www.peptidoscolombia.co/
- Optional post link: [research compounds documented by batch](https://www.peptidoscolombia.co/)
- Image (1280×800): /workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/indie-hackers-1280x800.png

## 13. Chrome Web Store Theme
- Account: existing nbkdevs Chrome Web Store account
- Package: /workspace/softrank/peptides-bulk/peptidoscolombia.co/browser-kits/chrome-theme.zip
- Unpacked source: /workspace/softrank/peptides-bulk/peptidoscolombia.co/browser-kits/chrome-theme/
- Name: Sage Laboratory Desk
- Short description: A calm sage, deep teal and warm ivory color theme inspired by a well-organized laboratory workspace.
- Description: Sage Laboratory Desk brings a quiet color palette to your browser, with deep teal tabs, a warm ivory toolbar and a new-tab background decorated with subtle molecular shapes. Changes only the browser's appearance; it requests no permissions and collects no data.
- Homepage URL (homepage_url in manifest): https://www.peptidoscolombia.co/
- Privacy policy URL: leave blank
- Store icon (128×128): /workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/chrome-theme-icon-128.png
- Screenshot (1280×800): /workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/chrome-theme-screenshot-1280x800.png
- Small promo tile (440×280): /workspace/softrank/peptides-bulk/peptidoscolombia.co/screenshots/chrome-theme-tile-440x280.png
- Permissions: theme only; no permissions, remote code or data collection.
- Timing: parent schedules Chrome, Firefox and Edge submissions across Dec 31 and Jan 1.

## 14. Tool E — GitHub Pages (automatic; no browser submission)
- Local folder: /workspace/softrank/peptides-bulk/peptidoscolombia.co/cuaderno-lotes-laboratorio-andes
- Repository: https://github.com/nbkdevs/cuaderno-lotes-laboratorio-andes
- Website: https://nbkdevs.github.io/cuaderno-lotes-laboratorio-andes/
- Target: [laboratory-tested peptides in Colombia](https://www.peptidoscolombia.co/)
