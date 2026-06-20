

def parse_word_chucks(text: str, chunk_size: int) -> list:
    """
    Parse a text into word chunks of a specified size.
    Args:
        text (str): The input text to be chunked.
        chunk_size (int): The maximum number of words in each chunk.
    Returns:
        list: A list of word chunks.
    """
    clean_lines=[]
    for line in text.splitlines():
        clean_line = line.strip().lstrip("#").strip()
        if clean_line:
            clean_lines.append(clean_line)

    words = " ".join(clean_lines).split()
    chunks=[]
    for i in range(0, len(words), chunk_size):
        content= ' '.join(words[i:i + chunk_size])
        chunks.append({
            "chunk_index": len(chunks),
            "content": content
        })
    return chunks
