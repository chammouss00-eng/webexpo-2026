# 🌐 DziD Platform Endpoints Documentation

This document lists all active URL endpoints and routes within the DziD digital government platform.

---

## 🔐 Authentication & Profile (`auth`)
| Route | URL Pattern | Description |
| :--- | :--- | :--- |
| **Login** | `/auth/login/` | User authentication page. |
| **Register** | `/auth/register/` | Citizen registration (requires NIN). |
| **Logout** | `/auth/logout/` | Terminates session. |
| **Dashboard** | `/auth/dashboard/` | Main hub with Digital ID and service shortcuts. |
| **Profile** | `/auth/profile/` | Personal info and KYC status. |
| **KYC Upload** | `/auth/kyc-upload/` | Submit identity documents for verification. |
| **Notifications** | `/auth/notifications/` | View and manage system alerts. |

---

## 🏠 Housing Tracker (`housing`)
| Route | URL Pattern | Description |
| :--- | :--- | :--- |
| **My Applications** | `/housing/applications/` | List of all housing files (AADL, LPP, etc). |
| **Application Detail** | `/housing/applications/<id>/` | Detailed status tracking for a specific file. |

---

## 📋 Administrative Documents (`administrative`)
| Route | URL Pattern | Description |
| :--- | :--- | :--- |
| **My Documents** | `/administrative/my-documents/` | Read-only vault of issued certificates. |
| **Document Preview** | `/administrative/document/<id>/` | Detailed view with QR verification code. |

---

## 💰 Finance & Taxes (`finance`)
| Route | URL Pattern | Description |
| :--- | :--- | :--- |
| **Tax List** | `/finance/taxes/` | Overview of all unpaid taxes and dues. |
| **Unpaid Summary** | `/finance/unpaid-taxes/` | Detailed breakdown of financial obligations. |

---

## 🏥 Health Insurance (`helth`)
| Route | URL Pattern | Description |
| :--- | :--- | :--- |
| **Health Status** | `/health/status/` | Dashboard for CNAS/CASNOS coverage. |
| **Active Policies** | `/health/active/` | List of currently valid insurance cards. |
| **Full History** | `/health/all/` | Full archive of previous insurance records. |

---

## 🚗 Transport (`transport`)
| Route | URL Pattern | Description |
| :--- | :--- | :--- |
| **My Vehicles** | `/transport/my-vehicles/` | Management of vehicles registered to user. |
| **Register Vehicle** | `/transport/register-vehicle/` | Add a new vehicle to the national database. |
| **Transport Dues** | `/transport/dues/` | Traffic fines and registration stickers status. |

---

## 🛠️ Developer Utility
| Route | Command | Description |
| :--- | :--- | :--- |
| **Data Seeder** | `python manage.py seed_data` | Management command to populate all models above. |

---
*Note: Most endpoints require an active session (`user_id` in session).*
