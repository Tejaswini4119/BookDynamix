import { storage } from "../storage";

export interface PricingPrediction {
    final_price: number;
    model_predicted_price: number;
    confidence_score: number;
    rules_triggered: string[];
    explanation: string;
}

export async function predictPriceForBook(bookId: number): Promise<PricingPrediction> {
    const book = await storage.getBook(bookId);
    if (!book) {
        throw new Error("Book not found");
    }

    // Construct payload for ML service
    const payload = {
        isbn: `978-${book.id}`, // Mock ISBN using ID
        title: book.title,
        author: book.author,
        genre: book.genre,
        current_price: book.price,
        cost_price: book.costPrice || book.price * 0.6, // Fallback if 0
        amazon_price: book.amazonPrice,
        walmart_price: book.walmartPrice,
        rating: book.rating,
        review_count: book.reviewCount,
        category_avg_price: 25.00, // Mock category avg
        min_competitor_price: Math.min(book.amazonPrice || 999, book.walmartPrice || 999),
        max_competitor_price: Math.max(book.amazonPrice || 0, book.walmartPrice || 0)
    };

    try {
        const response = await fetch("http://localhost:8001/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(payload),
        });

        if (!response.ok) {
            throw new Error(`ML Service failed: ${response.statusText}`);
        }

        const data = await response.json();
        return data;
    } catch (error) {
        console.error("Failed to call ML service:", error);
        throw error;
    }
}
