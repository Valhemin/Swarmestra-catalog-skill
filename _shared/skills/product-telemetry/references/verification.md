# Check tracking in a test environment

## Translate a question into evidence

“Khách hay bỏ bước nào khi đặt lịch?” Use the main flow, including failure and return visits. For a worked example, choose the shop time zone, a 24-hour completion window and one synthetic journey key per attempt. Count the first valid occurrence of each ordered step within an eligible journey. Keep the cohort open until the window and delivery allowance expire. Separate anonymous aggregates when approved linkage is unavailable.

| Signal | Owner and trigger | Exclude |
|---|---|---|
| booking_started | Booking feature when the service selection begins | Reload, rerender and opening an unrelated screen |
| slot_selected | Booking feature when a valid slot is chosen | Disabled slot, automatic suggestions |
| booking_confirmed | Trusted operation after durable confirmation | Button clicks, rejected requests, pending approval, replay |
| booking_cancelled | Trusted transition from active to cancelled | Repeated delivery or a failed cancellation |

If 100 eligible mature journeys started, 80 selected a slot and 60 confirmed, 20% left before selection and 25% of those selecting left before confirmation. Overall completion is 60%. Investigate errors and latency at the second step before attributing the drop to design. Count cancellations separately. Use actual records to report total bookings, including customers outside the optional analytics cohort.

## Automate the scenarios

- Inspect all destinations and local identifiers in a clean profile before any choice, after refusal, after analytics-only permission, after withdrawal, and after reload. Revoke while offline and then reconnect. Verify queued optional events stay suppressed. Test a shared device with two accounts. Confirm that the main task works without optional tracking.
- Assert each event at its declared boundary. For a conversion-only sink, invalid submission, successful commit and reload should give cumulative counts of 0, 1 and 1. Test navigation back, duplicate callbacks, concurrent requests, lost responses, retry, delayed events and an independent second booking. Verify the durable result and value in the correct currency. Check each correction against its original transaction.
- Exercise a provider failure in an isolated environment. Wait for observed flush or the documented delivery deadline. Inspect raw payloads before transforming them. Inject synthetic canaries into URL parameters, form fields and error text. Fail on unexpected destinations, personal fields, identifiers, unapproved cookies and canary leakage. Keep raw captures private and short-lived.
- Test the actual delivery path into an authorized sandbox and compare the resulting count with expected eligible records. Provider preview, successful HTTP status, event validation, destination receipt and attribution are different observations. Record exactly which stages were checked.

## Reconcile a local capture

Use the [checker](../scripts/check_tracking.py) with Python 3.9+ for a deterministic test sink. Define the expected cases before running the test. The example observes only the booking confirmation adapter. Run the same check separately for other sinks or a destination export. Supply synthetic data only.

```json
{
  "run": "smoke-1",
  "build": "rc01",
  "environment": "test",
  "cases": {
    "denied": [],
    "confirmed": [
      {"destination": "sandbox", "name": "booking_confirmed", "properties": {"version": 1, "channel": "web"}}
    ],
    "withdrawn": []
  }
}
```

Have the test fixture independently write the same shape with observed arrays and an additional top-level field `"complete": true` only after every action, capture and flush check succeeds. Include every case, even those with zero events. Keep one positive control to detect a broken capture. For the confirmation case submit, simulate a lost response, retry and reload. The final conversion sink must have one record. Capture every emitted property. Use deterministic IDs and clocks where needed. The checker compares exact JSON types, fields, multiplicity, destination and order per case. For unordered delivery, group by independent operation or apply a documented order to both inputs while retaining duplicates.

```sh
python3 -I scripts/check_tracking.py /policy/expected.json /run/observed.json
```

Treat a nonzero exit as a failed comparison. Preserve the runner exit code and verify the trustworthiness of the inputs. An exact match covers the supplied arrays only. Check network leakage, consent behavior, capture coverage, destination processing and outcome correctness independently.

[OpenTelemetry sensitive data](https://opentelemetry.io/docs/security/handling-sensitive-data/) · [Google Analytics validation](https://developers.google.com/analytics/devguides/collection/protocol/ga4/validating-events)
