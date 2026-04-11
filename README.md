# 🇩🇿 DziD - Algeria's Integrated Digital Identity & Housing Platform

**DziD** is a state-of-the-art MVP designed to centralize Algerian government services into a single, secure, and user-friendly digital ecosystem. Built for the **WebExpo 2026**, this platform demonstrates the future of digital governance in Algeria, focusing on housing, identity, and administrative efficiency.

---

## 🚀 Key Modules & Features

### 🆔 Digital Identity (e-Citizen)
*   **Smart ID Card**: A premium digital representation of the National Identity Card with real-time NIN verification.
*   **KYC Verification**: Secure document upload system for identity validation.
*   **Profile Management**: Centralized hub for personal data, contact information, and verification status.

### 🏠 Housing Tracker
*   **Multi-Formula Support**: Track applications across AADL, LPP, LPA, and Social housing.
*   **Step-by-Step Tracking**: Real-time status updates from registration to key delivery.

### 📋 Administrative Documents
*   **Digital Vault**: Access official documents (Residence Certificates, Family Certificates, etc.) in a read-only, secure format.
*   **QR Verification**: Every document includes a unique QR code for instant authentication by official bodies.
*   **Expiry Tracking**: Stay informed with countdowns for document validity.

### 💰 Finance & Taxes
*   **Tax Management**: Unified view of property taxes, vehicle vignettes, and business fees.
*   **Arrears Tracking**: Clear visibility of outstanding dues with quick payment shortcuts.

### 🏥 Health & Social Security (CNAS / CASNOS)
*   **Insurance Status**: Instant validation of social security coverage.
*   **Policy Detail**: View active insurance policies, premium amounts, and provider information.

### 🚗 Transport & Logistics
*   **Vehicle Registry**: Manage all registered vehicles under a single NIN.
*   **Fines & Dues**: Track and pay traffic fines and annual registration fees.

---

<<<<<<< HEAD
## 🌐 Endpoints Documentation
For a complete list of URL routes and platform features, see [ENDPOINTS.md](./ENDPOINTS.md).

---

=======
>>>>>>> 3039171c15732390e0bcf08351c4041fb3de5c0c
## 🛠️ Technology Stack

*   **Backend**: Python / Django
*   **Frontend**: Tailwind CSS (Mobile-responsive, premium design system)
*   **Database**: SQLite (Optimized for MVP)
*   **Icons & Assets**: Inline SVGs, FlagCDN, and Dynamic UI Avatars.

---

## 📦 Getting Started

### 1. Installation
Ensure you have Python 3.10+ installed.
```bash
# Clone the repository
git clone [repository-url]
cd webexpo-2026/base

# Install dependencies
pip install django
```

### 2. Database Initialization & Seeding
The project comes with a high-fidelity data seeder to populate the platform with realistic Algerian mock data.
```bash
# Apply migrations
python manage.py migrate

# Seed the database (Default: 7 citizens + 1 primary test account)
python manage.py seed_data --count 10
```

### 3. Usage
Run the development server:
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000` in your browser.

---

## 🔑 Test Account
Use the primary test account to explore all features instantly:
*   **Email**: `test@dzid.dz`
*   **Password**: `password123`

---

## 📂 Project Structure
*   `auth/`: Handle Citizens, KYC, and Notifications.
*   `administrative/`: Document management and QR verification.
*   `housing/`: Housing application tracking logic.
*   `finance/`: Tax and payment systems.
*   `helth/`: Social security and health insurance integration.
*   `transport/`: Vehicle registration and transport dues.

---
<<<<<<< HEAD
*Created with ❤️ for the future of Digital Algeria.*
=======
*Created with ❤️ for the future of Digital Algeria.*
>>>>>>> 3039171c15732390e0bcf08351c4041fb3de5c0c
