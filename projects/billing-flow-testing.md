# Project 1: Billing Flow Testing

## Objective

Validate that users can successfully select a subscription plan, complete payment, and access the correct paid features after payment.

Billing is a high-risk flow because failures can directly affect revenue and user trust.

---

## Scope

The test covers:

- New user sign-up
- Subscription plan selection
- Payment page loading
- Successful payment
- Failed payment
- Subscription activation
- Error handling
- User redirection after payment

---

## Test Scenarios

| ID | Scenario | Expected Result |
|---|---|---|
| BF-001 | User selects a subscription plan | Selected plan is clearly highlighted |
| BF-002 | User clicks upgrade/subscribe | Payment page loads successfully |
| BF-003 | User completes payment successfully | User is redirected to dashboard or confirmation page |
| BF-004 | Payment fails | User sees a clear error message |
| BF-005 | User refreshes during payment | System handles the session safely |
| BF-006 | User double-clicks subscribe button | Duplicate payment/session should not be created |
| BF-007 | User logs out after payment | Subscription status should still be saved |

---

## Edge Cases Tested

- Invalid card details
- Slow network during checkout
- Browser refresh during payment
- User closes payment modal halfway
- Expired session during payment
- Double-click on payment button
- Returning user tries to subscribe again

---

## Sample Bug Report

### Title
Subscription flow fails after successful payment

### URL
https://example-app.com/billing

### Description
After completing payment successfully, the user is not redirected to the confirmation page and the subscription status is not updated immediately.

### Steps to Reproduce
1. Log in as a new user.
2. Go to the Billing or Subscription page.
3. Select any paid plan.
4. Complete payment using valid test card details.
5. Observe the redirect and subscription status.

### Expected Result
The user should be redirected to the dashboard or confirmation page, and the subscription status should update to active.

### Actual Result
The user remains on the loading page, and the subscription status does not update.

### Severity
Critical

### Priority
P0

### Impact
This blocks users from completing the paid subscription flow and can directly affect revenue.
