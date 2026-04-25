# Project 2: Regression Testing Strategy

## Objective

Ensure that new fixes or releases do not break existing functionality.

Regression testing is important because a feature can appear fixed while silently breaking another part of the product.

---

## Core Areas Covered

- Authentication
- Dashboard
- Billing
- Chat or messaging flow
- Settings
- User profile
- Integrations
- Mobile responsiveness

---

## Regression Checklist

| Area | What I Validate |
|---|---|
| Login | User can log in successfully |
| Logout | User can log out and session ends properly |
| Billing | Plans load, payment flow works, subscription status updates |
| Settings | User can update profile and save changes |
| Integrations | Integration buttons respond correctly |
| Mobile | Layout remains usable on smaller screens |
| Error Handling | Clear messages appear when something fails |

---

## Regression Testing Approach

1. Review the ticket or fix note.
2. Reproduce the original bug if possible.
3. Test the exact fix.
4. Test nearby flows that may be affected.
5. Check desktop and mobile views.
6. Review console/network errors if needed.
7. Update the ticket with clear retest notes.

---

## Sample Retest Note

The fix was retested successfully. The original issue no longer occurs, and the related billing flow now behaves as expected. I also checked nearby actions to confirm there was no visible regression.

---

## Sample Failed Regression Note

The original issue is partially fixed, but the final state still does not behave as expected. The button now responds, but the confirmation message does not appear after the action is completed. Returning this for further review.
