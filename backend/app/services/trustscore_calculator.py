from typing import List, Dict, Any
from app.services.genuka_client import GenukaClient

class TrustScoreCalculator:
    def __init__(self):
        self.client = GenukaClient()

    def calculate_score(self, access_token: str) -> Dict[str, Any]:
        """
        Calculates the TrustScore based on Genuka data.
        """
        # 1. Fetch real data
        orders = self.client.get_orders(access_token)
        customers = self.client.get_customers(access_token)

        # 2. Cold start / No data
        if not orders:
            return self._calculate_cold_start_score()

        # 3. Financial calculations
        # Assuming order object has 'total' as a number or string
        total_revenue = sum(float(o.get('total', 0) or 0) for o in orders)
        order_count = len(orders)
        avg_basket = total_revenue / order_count if order_count > 0 else 0
        customer_count = len(customers)

        # 4. Score Logic (Simplified for Hackathon)
        # Base score starts at 300
        score = 300

        # Add points for revenue
        if total_revenue > 1000000: score += 200
        elif total_revenue > 100000: score += 100

        # Add points for order volume
        if order_count > 50: score += 200
        elif order_count > 10: score += 100

        # Add points for customer base
        if customer_count > 20: score += 200
        elif customer_count > 5: score += 100

        # Cap at 1000
        score = min(score, 1000)

        return {
            "score": score,
            "metrics": {
                "total_revenue": total_revenue,
                "average_basket": avg_basket,
                "order_count": order_count,
                "customer_count": customer_count
            }
        }

    def _calculate_cold_start_score(self) -> Dict[str, Any]:
        return {
            "score": 300, # Base trust score
            "metrics": {
                "total_revenue": 0.0,
                "average_basket": 0.0,
                "order_count": 0,
                "customer_count": 0
            }
        }
