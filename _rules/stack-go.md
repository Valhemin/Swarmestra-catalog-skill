---
name: Go
category: Stack
default: off
description: Go error propagation, concurrency ownership and cancellation
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: go.mod present
---
- Follow the Go version in go.mod and existing package boundaries. Define narrow interfaces where callers need substitution. Return useful zero values only when the contract permits them.
- Wrap errors with operation context and preserve the cause for errors.Is or errors.As. Handle close and flush errors when they determine write success.
- Propagate context across request boundaries. Bound concurrency, specify who closes each channel and ensure every goroutine can exit on cancellation or early return.
- Use table-driven cases for boundary behavior and cleanup. Run the affected packages, vet and race checks where supported. Measure before optimizing.
