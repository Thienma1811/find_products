# -*- coding: utf-8 -*-
"""Isolated Claude API module using the official Anthropic Python SDK (`claude-opus-5-5`)."""


def generate_storefront_html_with_claude(brief_markdown: str, api_key: str | None = None) -> str:
    """Generate a single-file, human-crafted DTC storefront HTML from a structured CRO brief using Claude Opus 5.5."""
    import anthropic

    client = anthropic.Anthropic(api_key=api_key) if api_key else anthropic.Anthropic()

    system_prompt = (
        "You are a veteran American direct-to-consumer editorial art director and conversion copywriter. "
        "Build a complete, self-contained local index.html storefront page that looks unmistakably crafted by "
        "a human studio designer—never generic AI SaaS cards, no neon or purple gradients, no all-caps eyebrow spam, "
        "no filler phrases. Use crisp editorial typography, real visual hierarchy, an above-the-fold buy box with "
        "bundle pricing tiers (Single, Collector Bundle, Classroom/Family Pack), order-bump checkboxes, "
        "inside-the-edition preview cards, customer review photos/quotes, and a mobile sticky checkout bar. "
        "Return ONLY valid HTML starting with <!DOCTYPE html>."
    )

    with client.beta.messages.stream(
        model="claude-opus-5-5",
        max_tokens=32000,
        thinking={"type": "adaptive"},
        output_config={"effort": "high"},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=system_prompt,
        messages=[
            {
                "role": "user",
                "content": (
                    "Build a complete, ready-to-open local HTML storefront (`index.html`) based on this competitor "
                    "dissection and product brief:\n\n" + brief_markdown
                ),
            }
        ],
    ) as stream:
        final_msg = stream.get_final_message()

    if final_msg.stop_reason == "refusal":
        detail = getattr(final_msg.stop_details, "explanation", "Request declined by model policy.")
        raise RuntimeError(f"Claude declined generation: {detail}")

    text_out = "".join(block.text for block in final_msg.content if block.type == "text").strip()
    if "<!DOCTYPE html>" in text_out:
        text_out = text_out[text_out.index("<!DOCTYPE html>"):]
    if text_out.endswith("```"):
        text_out = text_out[:-3].strip()
    return text_out
