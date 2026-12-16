# Weekly website and Google reviews summary

Every Monday at 08:00 in the **n8n instance timezone**, this workflow:

1. Requests the URL in the Config node and records the HTTP status.
2. Requests [Places API (New)](https://developers.google.com/maps/documentation/places/web-service/place-details) for the Place ID in Config.
3. Emails a plain-text summary to `notifyEmail`.

The cron expression on the schedule node is `0 8 * * 1`. If you want that to be 08:00 in Bologna, set the n8n timezone to `Europe/Rome`. This file does not change the instance timezone.

A status from 200 to 399 is described as successful. Anything else, including a request that never returned a status, is described as not successful. It is one GET from wherever n8n is running. It does not measure response time, certificates, or other regions.

## What you connect

No key is stored in the workflow.

1. Edit **Config**:
   - `businessName` — shown in the subject. Default: `Your Business Name`.
   - `websiteUrl` — default `https://example.com`, which is a reserved example host, not your site.
   - `notifyEmail` — default `owner@example.com`, which is not an inbox. Point it at your own address before you activate the workflow.
   - `placeId` — default `REPLACE_WITH_GOOGLE_PLACE_ID`. Copy your id from Google's Place ID finder. The workflow skips the reviews call while the value still starts with `REPLACE_`.
2. On **Google reviews**, create a Header Auth credential. Name the header `X-Goog-Api-Key` and paste a key from a Google Cloud project where Places API (New) is enabled. Restrict the key. The workflow sends `X-Goog-FieldMask: displayName,rating,userRatingCount,reviews` itself.
3. Connect **Send summary** to Gmail. The "sent with n8n" line is turned off.

Both HTTP nodes are set to continue when they fail, so a reviews error still lets the email go out. The email says when the rating was missing.

## What the reviews section can and cannot say

Places API (New) returns `rating`, `userRatingCount`, and up to five review snippets. The summary prints those fields when they are present. It is not the Business Profile API and it is not a full history of your reviews. This template does not invent a rating when the request fails.

Run it once from the editor (the schedule does not have to fire) and read the email before you activate it.
