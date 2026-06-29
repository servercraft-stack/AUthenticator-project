# Decoupled Django Custom Authentication Engine

An enterprise-ready, robust backend authentication engine built with **Django 6.0**, **Django Rest Framework (DRF)**, **SimpleJWT**, and **django-allauth**. 

This system merges a highly scalable, stateless REST API layout (for external frontend web clients like React, Vue, Next.js, or mobile clients like Flutter and React Native) with standard secure stateful web hooks to seamlessly manage third-party social single sign-ons via **Google OAuth 2.0** and strict Multi-Factor Authentication (MFA) parameters (**TOTP Authenticator Apps like Google Authenticator or Authy, and Encrypted Backup Recovery Keys**).

---

## Technical Architecture Deep-Dive

The structural engine is architected around a dual-lane approach targeting a unified, email-identified database model (`apps.user.models.User`). This structure allows your application to balance decoupled API client interactions with traditional secure web redirects required by OAuth specs and multi-factor tracking protocols.

### 1. The Stateless REST Lane (`/api/auth/`)
* **Core Framework**: Django Rest Framework (DRF) & SimpleJWT.
* **Mechanism**: Custom views and serializers that issue cryptography-backed JSON Web Tokens (Access and Refresh token pairs) to client applications.
* **Responsibilities**:
  * Native consumer registrations with temporary account lockdowns.
  * Stateless token verification, secure token renewal (refresh loops), and explicit token blacklisting upon logout.
  * 6-digit Time-based/Cryptographic Email One-Time Password (OTP) verification pipelines.
  * Secure out-of-band password generation, reset workflows, and inline profile management.

### 2. The Stateful Social & Multi-Factor Lane (`/accounts/`)
* **Core Framework**: `django-allauth` core & `django-allauth` MFA extension module.
* **Mechanism**: Traditional session-backed, cookie-persisted web controller flows utilizing Django's standard backend template engine.
* **Responsibilities**:
  * Handling incoming and outgoing OAuth 2.0 handshake interactions with Google Authorization Servers.
  * Automatic profile ingestion, matching, and account binding layers.
  * Built-in setups for Multi-Factor Authentication, tracking cryptographic secret provisioning, rendering QR codes, and processing single-use recovery code indices.

---

## Workspace Directory Structure

```text
├── apps/
│   ├── base/               # Shared global infrastructure layer
│   │   ├── account_utils.py# Low-level cryptographic tools, token creators, and email dispatch routines
│   │   ├── choices.py      # Declarative system choice vectors (StatusChoices, UserTypeChoices)
│   │   └── models.py       # Global BaseModel injecting timestamp UUID fields into inherited tables
│   └── user/               # Isolated User Identity and Lifecycle Sub-domain
│       ├── adapters.py     # Allauth middleware intercept hooks managing global authentication barriers
│       ├── admin.py        # Customized Django administrative presentation components
│       ├── apps.py         # Sub-app structural registry context mapping namespacing
│       ├── managers.py     # Custom UserManager overriding username fields to use lowercase email roots
│       ├── models.py       # Custom AbstractBaseUser implementing PermissionsMixin for groups/permissions
│       ├── serializers.py  # Validation pipelines processing, typing, and sanitizing incoming fields
│       ├── urls.py         # Stateless REST API explicit path definitions
│       └── views.py        # Controller classes mapped with drf-spectacular OpenAPI descriptions
└── core/
    ├── __init__.py
    ├── asgi.py
    ├── settings.py         # Central system configuration clearinghouse
    ├── urls.py             # Top-level gateway URL route dispatcher
    └── wsgi.py