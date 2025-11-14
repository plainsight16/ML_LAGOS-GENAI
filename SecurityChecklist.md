## API Security and Safety Checklist

1. ### API Key Management

- Never hard-code API keys in source files.

- Add .env and other secret files to .gitignore.

- Rotate keys regularly or immediately after any suspected exposure.

- Use separate keys for development, staging, and production.

- Restrict key permissions to only the API endpoints and scopes required.

2. ### Cost Control and Usage Protection

- Set usage quotas or spending limits in your API provider dashboard.

- Enable billing alerts to detect unexpected spikes.

- Implement throttling or batching if your application might generate high request volume.

- Log request counts to understand and audit usage patterns.


3. ### Privacy and Data Handling

- Avoid sending sensitive or personally identifiable data unless absolutely required.

- Sanitize or mask user input before forwarding it to third-party APIs.

- Review the provider’s data retention and processing policies.

- Ensure all requests use HTTPS/TLS.

- Avoid storing or logging sensitive request or response content.