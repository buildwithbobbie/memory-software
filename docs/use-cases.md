# Use cases

Use these as starting prompts, not an exhaustive feature inventory.

| Scenario | Example prompt | Evidence to trace | Avoid |
|---|---|---|---|
| Shared UI | Remove the logo on login | Auth layout, linked screens, brand instances | Deleting pages or changing unrelated branding |
| Explicit local UI | Remove the logo only on login | Shared component configuration, other consumers | Propagating the change to signup |
| Data field | Add Applying For on Careers | Form, validation, payload, mapping, storage, admin, filters, exports | Inventing schema or pushing live migrations |
| Third-party integration | Add reference ID to order creation | API contract, external mappings, queue, fulfillment, tests | Breaking old clients or exposing PII |
| Business logic | Update a product price | Catalog, checkout, totals, receipts, payment amount contract | Changing unrelated products or real transactions |
| Feature removal | Remove a trial offering | Routes, navigation, feature flags, callers, tests | Deleting historical data or disabling payments |
| Security | Restrict admin-only actions | Role checks, backend authorization, route access, tests | Relying only on frontend visibility |
| Localization | Update a repeated message | Translation keys, mobile variants, error states | Changing translations without context |
| Cross-repo | Rename a shared API field | Server, mobile/web clients, version compatibility | Claiming verification of unavailable repositories |

For every scenario, the desired output is an accurate change summary: what was discovered, changed, verified and still blocked.
