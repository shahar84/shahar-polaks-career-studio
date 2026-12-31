# Career Studio MCP exporter

Run a single container with one server process behind a TLS proxy. Tokens and files live in that process for up to 600 seconds. Scaling replicas or restarting the process breaks outstanding downloads. The service needs no database, API key or external file store.

## Deployment

From the repository root run `docker build -f exporter/Dockerfile -t career-export .`. Supply the exact external HTTPS origin in PUBLIC_BASE_URL without a path. On a Docker Space the server can read SPACE_HOST automatically. Route POST /mcp, GET / and GET /download/* to port 7860 or set PORT. Preserve the original Host header. Keep the container unprivileged. Set memory and CPU limits, use temporary disk for /tmp and block unnecessary outbound traffic. Disable proxy access logs for download paths where possible. Use an edge rate limit before opening the public service. The application also limits concurrent renders, calls per minute, request size and in-memory storage.

The server has no account system. Anyone who has a link can download the corresponding file until it expires. Do not paste personal data in infrastructure logs, tickets or demos. Confirm the hosting provider's data processing policy and update the privacy notice if required before release.

## Verification

Use Python 3.12 with exporter/requirements.txt, PyMuPDF and PyYAML installed. A local run of the service also needs LibreOffice Writer, fontconfig, Liberation and DejaVu fonts.

- Run `python -m exporter.server` for a loopback-only development instance with no origin set.
- Run `python -m exporter.check http://127.0.0.1:7860 /tmp/cv-examples` in a second shell. This uses fictional inputs and checks actual downloads.
- Run `python -m unittest exporter.test_server` for expiry, independent tokens and conversion failure.
- For a deployed service run `python scripts/package_mcp.py "$PUBLIC_BASE_URL"`. The builder tests the remote endpoint before writing the directory ZIP. Use `--demo` with a verified reviewer-accessible recording URL for the final package. Never upload the separate 0.12.0 skills-only ZIP or the server deployment archive.

## Directory review

Connect the live /mcp in the development host. Use the prompts in review.json. Show the plugin name, approval of the fictional text, both links and the downloaded Word and PDF. Show Hebrew direction and a request that should not trigger an export. Hide other tabs, credentials and download tokens. Supply a recording that reviewers can view without signing in.

The five positive cases cover paired files, individual formats, Hebrew and content omission. The three negative cases cover feedback, email and fabricated content. The synthetic client smoke tests exercise tool behavior directly. All eight host conversation cases remain unrun until the development connection exists. Repeat them on the saved portal version and check its imported metadata, scans and required developer attestations before submitting.
