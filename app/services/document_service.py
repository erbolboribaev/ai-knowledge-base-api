import re


def split_text_into_chunks(
    text: str,
    chunk_size: int = 120,
    chunk_overlap: int = 25,
) -> list[str]:
    """
    Split a document into chunks for RAG.

    Markdown documents are split into sections at headings first, so each
    topic ends up in its own chunk. Long sections (or plain text without
    headings) are then split into overlapping windows of words.

    chunk_size and chunk_overlap are counted in WORDS, not characters.
    """
    text = text.replace("\r\n", "\n").strip()
    if not text:
        return []

    # Split before every line that starts with a Markdown heading ('#' ... '######')
    sections = re.split(r"\n(?=#{1,6}\s)", text)

    chunks: list[str] = []
    for section in sections:
        # Collapse whitespace inside the section
        words = re.sub(r"\s+", " ", section).strip().split(" ")
        if not words or words == [""]:
            continue

        start = 0
        while start < len(words):
            end = start + chunk_size
            chunks.append(" ".join(words[start:end]))

            if end >= len(words):
                break

            # Next window starts chunk_overlap words before the previous end
            start = end - chunk_overlap

    return chunks