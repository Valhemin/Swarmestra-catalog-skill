# Worked example — booking by phone

> Mình muốn làm app để khách tự đặt lịch cắt tóc trên điện thoại.

Start with the customer choosing an available slot and the shop seeing the same appointment. A responsive browser flow is a reversible starting point when no store distribution or device capability is required. Use existing project constraints first. Keep any sample hours, stylist availability and appointment length visible as examples.

## What needs a decision

If two calendars are in use, clarify which controls availability. “Tiệm muốn tự duyệt hay để khách đặt xong là có lịch ngay? Nếu tiệm vẫn nhận lịch qua điện thoại, mình đề xuất duyệt trước để tránh trùng giờ.” Work on browsing, validation and isolated booking checks while that question is open. Confirm the cancellation or deposit policy only if that feature is in scope. Use synthetic customers, a local clock and a private test shop.

## An example after the owner chooses immediate confirmation

Assume a single stylist, a 30-minute service and one authoritative calendar in the shop's time zone. The trusted booking operation owns availability and writes. The customer and staff views share time formatting and controls. Enforce non-overlap in the transaction that reserves the time. Hiding a taken slot on screen provides feedback while the trusted operation protects against stale screens.

| Outcome | Automated exercise | Observable evidence |
|---|---|---|
| Correct hours | At a 17:00 closing, start at 16:30 and one allowed increment later. Repeat at the day boundary using the shop clock | Only the first fits. Stored and displayed start times agree on devices in another time zone |
| Successful booking | From a narrow screen choose a time, submit with a test identity, reopen and read in the staff view | One durable appointment with the same reference, time and stylist. Focus reaches the confirmation |
| Bad input | Submit an invalid field, correct it and retry using the keyboard | An accessible error preserves other answers. Invalid submission creates zero appointments. Correction succeeds once |
| Competing customers | Synchronize two independent sessions against one slot in an isolated real store. Repeat with overlapping start times | One confirmation. The other customer sees new availability and can choose another slot. One reservation for the contested interval |
| Lost response | Interrupt the response after commit. Retry the identical operation and then change the time under the same key | Original reference on replay, conflict on changed details, one reservation and at most one confirmation event |
| Privacy | With another customer's session, open the direct link and request a change through the normal service interface | Documented denial, no private fields, appointment unchanged, no outgoing event |
| Cancellation, if included | Apply the shop's cutoff on both sides and exactly at the boundary. Repeat a cancellation | Availability and any sandbox refund follow the chosen policy exactly once. A rejected cancellation preserves the booking |

For manual approval, change the expected initial state to pending. Verify the chosen hold and expiry behavior, rejection, approval permissions and concurrent approvals. Only a successful approval can produce the final confirmation. Keep scenarios for supported prior records.

## What the shop owner can see

Use the stored appointments to show how many bookings actually succeeded. Track cancellations separately. A failed text message may leave a valid booking, so show delivery failures independently. Where optional measurement is authorized, count eligible starts, time selections and confirmations within the same period. Verify that refusing measurement leaves booking available and sends no optional events. Test one alert for duplicate reservations and another for interrupted delivery using a safe destination. State when the counts last refreshed and which steps remain unobserved.

## Finish the work

Use the established test runner. Pair fast policy tests with real transaction checks and a browser journey. Verify that removing a conflict check in a disposable copy makes the relevant test fail for the intended reason. Inspect the actual result after reload and compare the expected cases with reports. Run the candidate on supported targets. Verify notification delivery in an approved test account if delivery is required. A captured local event proves only that the event was produced.

A concise handoff after successful local tests, with a required text service still unavailable, might read as follows. Replace the example with observed results and a real preview location.

> Bạn có thể mở bản thử và chọn “Đặt lịch”. Mình đã thử hai người đặt cùng giờ, chỉ một lịch được ghi nhận. Tin nhắn xác nhận đang được mô phỏng. Chưa nên mở cho khách đến khi kiểm tra được việc gửi và nhận tin trong tài khoản thử của tiệm.

After an authorized release, verify the deployed version and permitted test journey. Monitor confirmed bookings against stored appointments, duplicate reservations, delivery failures and response time. Stop expansion on a duplicate or disclosure. Use the agreed recovery path and reconcile already confirmed appointments before retrying any notification.
