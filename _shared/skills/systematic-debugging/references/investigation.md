# Isolate a multi-layer failure

Use one successful and one failing request with the same build and fixture. Redact sensitive values. Compare a narrow set of fields at each boundary.

| Boundary | Evidence | Discriminating check |
|---|---|---|
| Input to client | Selected entity, revision and submitted value | Repeat with the same input and a fresh state |
| Client to handler | Serialized shape, correlation ID, response | Compare the value before and after serialization |
| Handler to storage | Transaction outcome, version, rows affected | Check authoritative state immediately after the write |
| Storage to reader | Snapshot age, cache generation, replica lag | Compare the ordinary read with a consistent read |
| Reader to UI | Response order, current selection and rendered value | Deliver the older response last |

Find the first boundary that differs, then isolate one cause. If storage has the new value and a consistent read is correct, a failed write is unlikely. If both responses carry the right values but the screen regresses after an old response arrives, test the client’s response ordering.

Construct a failing case with deterministic synchronization. Repeat the same case after the fix and reverse the event order as a control. Record the first divergence, the evidence that ruled out a competing cause and the last verified result.

See [trace an invalid value](root-cause-tracing.md), [place validation](defense-in-depth.md) and [wait for conditions](condition-based-waiting.md).
