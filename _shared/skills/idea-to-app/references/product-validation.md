# Check whether a product helps people finish the job

Use this for a new product, a change to a critical journey or a question about product value. Keep the decisions in the existing brief or task. For a small edit use the relevant check inline.

## Before committing to a design

1. Identify the user, their current workaround, the point of friction and who handles the result. Check existing support requests, records or research when available. Label guesses. A feature request alone leaves the scale of the problem unknown.
2. Write the assumption that would change the design most if wrong. Test it at the lowest reasonable cost. A prototype can show whether someone understands a choice. A transactional test can show whether two reservations overlap. Choose the evidence that answers the question.
3. Define a useful result and one way it could come at someone else's expense. Choose a comparison period, eligible population and decision rule before reviewing the results. Use current practice as a baseline when available. Leave missing figures unknown.
4. For exploration, present the options and the next decision. For an authorized build, implement the smallest complete path first and finish the rest of the requested scope. Continue reversible work while consequential decisions are pending.

## Try it without the developer's shortcuts

- Start with a clean profile and the same permissions, language, device and entry point as the intended user. Check the first visit, empty state and first useful result. If the app needs initial data, exercise the owner's normal setup with synthetic values. A preloaded demonstration can hide a missing setup step.
- Run the main task without a private link, privileged account or database edit. Close and reopen the product. Check that the person can find the result again, recover from an interruption and get help. Automate the repeatable checks.
- Exercise the other side of a handoff. Use a separate session with ordinary staff permissions. Verify that staff can find and act on the same record. Check what happens when staff change availability while a customer has an old screen open.
- For products with repeat use, come back at the next meaningful interval using a controlled clock where possible. Verify that prior work, preferences and pending actions are still correct. For one-time services verify proof of completion and the support path.

## Example decision for a salon

The owner wants to spend less time handling bookings by phone. Customers need to know whether their appointment is final. A full calendar can still mean more work for staff.

| Question | Check | Decision |
|---|---|---|
| Can the shop start on its own? | From a fresh shop, enter hours and a service using the supported setup. Book from a different session. Confirm the staff calendar shows the same time and reference | If only seeded shops work, repair setup before offering self-service |
| Do people understand the result? | With permission, give a likely customer a task such as “Find a time for a haircut after work on Thursday.” Ask what they expect to happen next. Record any help needed and compare their answer with the stored status | If a pending request looks final, clarify the status and test it again |
| Did the change help? | Compare total staff minutes spent handling booking requests per 100 confirmed appointments across comparable periods and channels. Include time spent on unsuccessful attempts. Check abandoned attempts and duplicate reservations separately | If assistance drops while abandoned attempts rise, investigate who could no longer book before expanding |

For example, 60 staff minutes for 40 confirmed appointments works out to 150 minutes per 100 appointments. A later 50 minutes for 25 appointments works out to 200 minutes per 100. Total time fell while the work per appointment rose. If there were no confirmed appointments, report the time and zero completions separately. If the service only records calls, label the comparison as call volume and leave time savings unverified.

Use existing permitted records first. Obtain authorization before outreach, recording or new collection. Use synthetic details in a test environment. A walkthrough by an assistant can expose friction. Evidence about what people actually understood requires observation or feedback from those people.

## Decide what to change

Describe the observed result, who was affected, what remains uncertain and the smallest next action. Keep product assumptions separate from release requirements. Missing feedback limits claims about usefulness. A failed required journey blocks a launch recommendation. For an authorized pilot, agree on the audience, observation window, conditions for stopping and who will review results. Turn confirmed problems into regression cases.

[Usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) · [Measuring service outcomes](https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service)
