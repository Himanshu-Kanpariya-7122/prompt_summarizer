def basic_prompt(article, format_type="paragraph"):
    if format_type == "bullet":
        return f"Summarize the following news article into concise bullet points:\n\n{article}"
    return f"Summarize the following news article in a short paragraph:\n\n{article}"

def few_shot_prompt(article, format_type="paragraph"):
    example_article = "Apple released the new iPhone 15 with USB-C port and improved battery life."
    example_summary = "- Apple launched iPhone 15\n- Features USB-C port\n- Improved battery life"

    if format_type == "bullet":
        return f"""Here is an example:

Article: {example_article}
Summary:
{example_summary}

Now summarize this article in bullet points:
{article}"""
    return f"""Here is an example:

Article: {example_article}
Summary:
Apple released the iPhone 15, featuring a USB-C port and better battery life.

Now summarize this article in a paragraph:
{article}"""
