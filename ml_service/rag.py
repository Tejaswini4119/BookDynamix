from typing import Dict, Any, List

class RAGTool:
    def __init__(self):
        # In a real scenario, this would load embeddings and a vector index
        # For this prototype/CPU constraint, we use simulated metadata retrieval
        pass

    def get_context(self, book_title: str, author: str, genre: str) -> str:
        """
        Retrieve contextual information about providing justification for the price.
        """
        # Simulated context based on genre
        genre_context = self._get_genre_norms(genre)
        author_context = self._get_author_reputation(author)
        
        return f"{genre_context} {author_context} Comparison with similar titles suggests this pricing strategy aligns with current market behavior."

    def _get_genre_norms(self, genre: str) -> str:
        norms = {
            "fiction": "Fiction titles typically command standard retail pricing with high elasticity.",
            "non-fiction": "Non-fiction often sustains higher price points due to educational value.",
            "thriller": "Thrillers are highly competitive; pricing should match mass-market expectations.",
            "sci-fi": "Sci-Fi readers are loyal but price-sensitive to new releases.",
            "fantasy": "Fantasy epics often justify premium pricing due to length and brand loyalty."
        }
        return norms.get(genre.lower(), "Standard market pricing applies to this category.")

    def _get_author_reputation(self, author: str) -> str:
        # Simple simulation
        if "Obama" in author or "Rowling" in author or "King" in author:
            return "This author is a top-tier brand, allowing for premium pricing flexibility."
        return "Author brand strength is moderate, suggesting competitive pricing is safest."
