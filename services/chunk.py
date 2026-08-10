import re

class ChunkService:
    """Service responsible for splitting large texts into manageable chunks."""

    def chunk_text(self, text: str, chunk_size: int, chunk_overlap: int) -> list[str]:

        chunks: list[str] = []
        normalized_text = self.normalize_text(text)

        if not normalized_text:
            return chunks

        if chunk_overlap >= chunk_size:
            raise ValueError("chunk_overlap must be less than chunk_size")

        length = len(normalized_text)
        start = 0

        while start < length:
            end = min(start + chunk_size, length)

            if end < length:
                boundary = normalized_text.find(" ", end)
                if boundary != -1 and boundary - end < 80:
                    end = boundary

            piece = normalized_text[start:end].strip()

            if piece:
                chunks.append(piece)

            if end >= length:
                break

            start = max(end - chunk_overlap, 0)

        return chunks

    def normalize_text(self, text: str | None) -> str:
        """Cleans up the text by removing excessive newlines and spaces."""
        if text is None:
            return ""

        text = text.replace("\r\n", "\n")
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()

            
                