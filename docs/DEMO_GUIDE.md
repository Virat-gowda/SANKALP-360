# SANKALP 360 — Live Demo & Two-Laptop Guide

## 1. Quick Start (Local)
```bash
npm install
npx prisma migrate deploy
npm run db:seed
npm run ai:seed
npm run build
npm run start -- -H 0.0.0.0 -p 3000
```
Optional background AI worker process:
```bash
npm run worker
```

## 2. Demo Accounts (Local Demo Only)
- **Admin**: `admin@sankalp360.dev` / `admin@sankalp`
- **Staff / Responder**: `responder@sankalp360.dev` / `responder@sankalp`
- **Citizen / User**: `user@sankalp360.dev` (or register any new account at `/auth/register`)
- **Observer**: `observer@sankalp360.dev` / `observer@sankalp`

## 3. Complete MIT Store Judge Scenario
1. **Register / Login (Laptop 1 — Citizen)**: Open `/auth/register`, create an account, verify via `/auth/outbox`, and sign in.
2. **Register Domain**: Open `/admin/domains`, click **Prefill MIT Store** (or enter custom details), and submit (`PENDING_REVIEW`).
3. **Approve Domain (Laptop 2 — Admin)**: Sign in as Admin at `http://<HOST_IP>:3000/auth/login`, open `/admin/domains`, and click **Approve & Publish** on MIT Store.
4. **Submit Over-MRP Complaint (Laptop 1 — Citizen)**: Press `Ctrl+K` and search `MIT Store`, or open `/incidents/new`, select `MIT Store (mit-store)`, enter Printed MRP `50` and Amount Charged `65`, attach invoice/image proof, and submit.
5. **Watch AI Intelligence & Chat**: Open `/ai-workforce`, select **Rahul Verma** or **Vikram**, ask about the MIT Store complaint, and inspect the MRP calculation (`₹15` difference) and `Legal Metrology` recommendation.
6. **Approve Referral & Resolve (Laptop 2 — Admin/Staff)**: Open `/authorities` to approve the `Legal Metrology` referral (`DEMO NOTIFICATION — NOT SENT TO AN EXTERNAL AUTHORITY` when no webhook is configured), and update/resolve the case on `/incidents/[id]` or `/corporate-floor`.
7. **Live Tracking (Laptop 1 — Citizen)**: View real-time public updates on `/track/[code]`.

## 4. Dual Cosmic Theme Toggle
Use the **Sun / Moon** pill in the top header (or `/settings`) to switch instantly between **Bright Sky (Light Mode)** and **Cosmic Space (Dark Mode)**. Preference persists in `localStorage`.
