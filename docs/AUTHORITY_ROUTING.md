# SANKALP 360 — Authority Routing & Jurisdiction Engine

## Design Principles
1. **Explainable Guidance**: AI recommends authorities based on domain, category, and extracted facts (such as MRP vs selling price overcharge), never declaring guilt or filing externally without human review.
2. **No Automatic Police Escalation**: Consumer/retail pricing complaints route to `Legal Metrology` (`PRIMARY`) and `Consumer Protection` (`SECONDARY`). Police (`POLICE_112`) is only recommended for safety/criminal indicators.
3. **Human Approval Gate**: `AuthorityReferral` starts in `PENDING_APPROVAL`. An authorized Admin/Staff reviewer must approve it via `/authorities` (`POST /api/authority-referrals/[id]/acknowledge`).
4. **Honest Integration Status**:
   - `WEBHOOK`: Dispatches via configured integration (`SENT`).
   - `MANUAL_REFERRAL`: Marks as `MANUAL_REQUIRED` and displays `DEMO NOTIFICATION — NOT SENT TO AN EXTERNAL AUTHORITY` so demo referrals are never misrepresented as official filings.
