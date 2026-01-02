from typing import List, Dict, Any, Tuple

def apply_rules(
    predicted_price: float, 
    context: Dict[str, Any]
) -> Tuple[float, List[str]]:
    """
    Apply hard rules to the predicted price.
    Returns (clamped_price, list_of_rules_triggered).
    
    Context must contain:
    - cost_price
    - min_competitor_price
    - current_price (for volatility check)
    - publisher_min_price (optional)
    """
    
    final_price = float(predicted_price)
    reasons = []
    
    # Extract constraints with defaults
    cost_price = float(context.get('cost_price', 0.0))
    min_competitor = float(context.get('min_competitor_price', 0.0))
    current_price = float(context.get('current_price', 0.0))
    publisher_min = float(context.get('publisher_min_price', 0.0))
    
    # --- 1. Cost Floor Rule ---
    # Rule: Price must be >= Cost * 1.05 (5% margin minimum)
    margin_floor = cost_price * 1.05
    if final_price < margin_floor:
        final_price = margin_floor
        reasons.append("COST_FLOOR_HIT")

    # --- 2. Publisher / Legal Rule ---
    if final_price < publisher_min:
        final_price = publisher_min
        reasons.append("PUBLISHER_MIN_HIT")

    # --- 3. Competitive Safety (Anti-Price War) ---
    # Rule: Do not go more than 5% below the lowest competitor to avoid racing to bottom
    if min_competitor > 0:
        undercut_floor = min_competitor * 0.95
        if final_price < undercut_floor:
            final_price = undercut_floor
            reasons.append("ANTI_PRICE_WAR_CLAMP")

    # --- 4. Volatility Control ---
    # Rule: Max price change per update = +/- 20%
    if current_price > 0:
        max_increase = current_price * 1.20
        max_decrease = current_price * 0.80
        
        if final_price > max_increase:
            final_price = max_increase
            reasons.append("VOLATILITY_CAP_UPPER")
        elif final_price < max_decrease:
            # Only clamp down if we haven't already hit a higher floor (like cost)
            # But floors should take precedence, so we check if this decrease is allowed by cost
            if final_price < margin_floor:
                pass # Already handled by cost floor
            else:
                final_price = max_decrease
                reasons.append("VOLATILITY_CAP_LOWER")

    return round(final_price, 2), reasons
