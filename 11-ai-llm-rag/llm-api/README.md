# LLM API exercise

Create an endpoint that accepts a question, calls your chosen provider's SDK,
handles timeout/rate-limit/provider errors, and returns the answer plus usage
metadata. Keep the API key in `OPENAI_API_KEY` or the provider's environment
variable. Check the provider's current SDK documentation for exact code because
SDK interfaces can change.
