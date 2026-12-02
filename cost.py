# What a run costs, from the token counts the API returns with every response.
import os

# USD per million tokens (input, output): https://platform.claude.com/docs/en/about-claude/pricing
PRICES = {
    "claude-opus-5-5": (4, 20),
    "claude-sonnet-5-5": (2, 10),
    "claude-haiku-5-5": (0.10, 0.50),
}
INR_PER_USD = float(os.environ.get("INR_PER_USD", 88))


class Cost:
    def __init__(self, model):
        self.model = model
        self.input = self.output = self.cache_write = self.cache_read = 0

    def add(self, usage):
        self.input += usage.input_tokens
        self.output += usage.output_tokens
        self.cache_write += usage.cache_creation_input_tokens or 0
        self.cache_read += usage.cache_read_input_tokens or 0

    def tokens(self):
        return self.input + self.output + self.cache_write + self.cache_read

    def inr(self):
        price_in, price_out = PRICES.get(self.model, PRICES["claude-opus-5-5"])
        # cache writes cost 1.25x input, cache reads 0.05x: that's why caching matters
        dollars = (self.input + 1.25 * self.cache_write + 0.05 * self.cache_read) * price_in + self.output * price_out
        return dollars / 1e6 * INR_PER_USD

    def __str__(self):
        return f"{self.tokens():,} tokens, ₹{self.inr():.2f} on {self.model}"
