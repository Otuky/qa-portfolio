# Project 4: Bug Report Samples

These are sample NDA-safe bug reports that show how I document issues clearly for developers.

---

## Bug 1: Critical Billing Issue

### Title
Subscription plans do not load when user tries to upgrade

### URL
https://example-app.com/settings/subscription

### Description
When a new user tries to upgrade from the subscription page, the available plans do not load. This blocks the user from selecting a plan and completing payment.

### Steps to Reproduce
1. Create a new user account.
2. Complete onboarding.
3. Go to Settings.
4. Open the Subscription page.
5. Click Upgrade Plan.
6. Observe the plan selection area.

### Expected Result
Available subscription plans should load and the user should be able to select a plan.

### Actual Result
No subscription plan is displayed, so the user cannot proceed with payment.

### Severity
Critical

### Priority
P0

---

## Bug 2: Regression Issue

### Title
Formatted bullet list is not preserved after sending message

### URL
https://example-app.com/chat

### Description
When a user applies bullet list formatting to multiple lines in the message input and sends the message, the sent message does not preserve the formatting.

### Steps to Reproduce
1. Open the chat page.
2. Type multiple lines of text.
3. Highlight the text.
4. Apply bullet list formatting.
5. Send the message.
6. Observe the message in the chat body.

### Expected Result
The sent message should preserve the bullet list formatting.

### Actual Result
The message is sent as plain text without the bullet list formatting.

### Severity
Medium

### Priority
P2

---

## Bug 3: UX Validation Issue

### Title
Required field validation does not identify missing fields clearly

### URL
https://example-app.com/onboarding

### Description
When the user submits a form with missing required fields, the system shows a general error message but does not clearly indicate which fields need attention.

### Steps to Reproduce
1. Open the onboarding form.
2. Leave one or more required fields empty.
3. Click Submit.
4. Observe the validation message.

### Expected Result
Each missing required field should be clearly highlighted with a helpful message.

### Actual Result
A general error message appears without pointing the user to the specific missing field.

### Severity
Medium

### Priority
P2
