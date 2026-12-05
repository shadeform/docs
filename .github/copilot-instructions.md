# Copilot code review

This is the public Shadeform documentation. A wrong price, a made-up certification, or a page linked from the navigation that does not exist can ship to docs.shadeform.ai.

## Approve when

The pull request changes documentation under the existing content directories, the GitHub `test` check passed, and none of the blocks below apply. A wording or formatting nit is not a reason to withhold approval.

On a follow-up review, a thread the author resolved, including one marked won't fix or incorrect, is closed. Do not repeat it. If no block below is still open and the `test` check passed, approve.

## Block when

- A page states a price, a GPU count, an availability claim, a certification, or a customer name that the diff does not already contain.
- `docs.json` links a page that has no `.md` or `.mdx` file.
- The diff adds a token, a connection string, or a webhook.

## Tests

Pull requests run `scripts/check_docs_pages.py`. Do not approve while that check is failing.
