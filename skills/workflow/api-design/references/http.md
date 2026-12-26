# HTTP API rules

Apply only the sections relevant to the operation. Respect method and status
semantics. Keep established naming and response shapes for supported consumers.

## Resources and routes

- Use stable resource identities such as `/invoices/{id}`. Nest for ownership or
  scoped identity. Put filters and pagination in queries and writes in bodies.
  Avoid GET bodies and keep secrets out of URLs, logs and history.
- A transition with its own identity or lifecycle can be a resource, such as
  `POST /invoices/{id}/cancellations`. Otherwise an explicit POST action can fit.
  Define allowed states, effects and behavior on duplicate or invalid requests.

## Methods and write semantics

| Method | Contract to check |
| --- | --- |
| GET / HEAD | Read without requested domain mutations; logging is incidental. HEAD returns no content. Never use GET for confirmation, deletion, or payment effects. |
| POST | Create in a collection or process an explicit action. Define generated identity, effects, and whether retries require deduplication. |
| PUT | Create or replace state at the target URI; define writable representation and omitted-field behavior. Do not label a merge-only partial update PUT. |
| PATCH | Apply a defined patch format; specify omitted/null values, array edits, validation, and atomic application. PATCH is not inherently idempotent. |
| DELETE | Remove the target association; define soft deletion, downstream effects, and repeated/missing-resource outcomes. Repetition must not repeat the intended effect. |

PUT and DELETE idempotence concerns intended effects, not identical responses.
For PATCH, declare the media type and semantics; do not assume every JSON object is
a standardized patch. Reject a failed patch without partially applying it.
Where lost updates matter, define version checks, for example ETag with If-Match,
or an existing revision contract. State how clients recover after conflicts.

## Responses and errors

- Use 200 for success with content, 201 for creation (usually with Location),
  202 for unfinished work and 204 for success without content. For 202, explain
  how to observe completion if callers need the outcome.
- Return an empty collection as a successful list response with an empty result,
  not a missing-resource error. Distinguish a missing parent or individual resource.
- Separate malformed requests (400), absent/invalid credentials (401, with an
  appropriate WWW-Authenticate challenge), denied permission (403), and missing
  resources (404). A deliberate 404 concealment policy must be consistent.
- Distinguish current-state conflict (409), failed request precondition (412),
  unsupported request media type (415), unacceptable response media type (406),
  and syntactically valid but unprocessable content (422). Choose and document
  400 versus 422 validation policy consistently; not every business failure is 409.
  Methods implemented by the server but disallowed for the target use 405 with
  Allow; unrecognized or unimplemented methods use 501. Rate limits use 429;
  temporary service unavailability can use 503. Specify retry advice only when supported.
- Do not hide a failed operation inside 200. For deliberate batch protocols,
  distinguish envelope success from per-item failures and document partial effects.
- Keep one documented error shape with a stable machine-readable discriminator,
  actionable detail, and field locations for validation failures. Clients must not
  parse human prose for control flow. Preserve an existing suitable shape; consider
  RFC 9457 Problem Details for a new one. Avoid stack traces and secret values.

## Representations and validation

- Declare media types and negotiation behavior.
- Specify required, writable, read-only, nullable, defaulted, and clearable fields.
  Define types, ranges, string/collection bounds, enum handling, and cross-field
  rules from domain requirements. Reject or explicitly ignore unknown fields;
  never accidentally bind arbitrary input to privileged model properties.
- Fix representations for identifiers, timestamps/time zones, durations, money,
  and large numbers using consumer precision needs. Define coercion deliberately;
  avoid different interpretation of the same value across operations.
- Validate before effects; state transactional or partial behavior across multiple
  writes. Check ownership and tenant access on resources, nested parents, related
  identifiers, and restricted writable fields rather than only at route entry.

## Lists, retries, and caching

- Define supported filters and ordering, including invalid parameters. If paging
  is needed, choose cursor or offset for the traversal. Define stable tie-breaking,
  limits, the final page and behavior under concurrent changes. Bind opaque cursors
  to the selection, handle invalid or expired cursors and recheck authorization.
- Check whether idempotence suffices before adding deduplication keys.
  Retry-After guides timing but cannot make a non-idempotent write safe.
- Choose explicit cache policy where freshness or confidentiality matters. Separate
  private reuse, shared caching, and no-store; no-cache permits storage with
  revalidation. Include relevant Vary dimensions for negotiated representations.
  Do not allow shared caches to mix user/tenant responses. If conditional reads
  are supported, define validators and 304 responses without content.

## Technical sources

- [RFC 9110](https://httpwg.org/specs/rfc9110.html): methods, status codes,
  negotiation, validators, and preconditions.
- [RFC 5789](https://www.rfc-editor.org/rfc/rfc5789.html): PATCH semantics and atomicity.
- [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html): machine-readable error details.
- [RFC 9111](https://httpwg.org/specs/rfc9111.html): cache controls and reuse.
