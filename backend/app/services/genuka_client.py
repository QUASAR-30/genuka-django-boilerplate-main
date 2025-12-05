import requests
from typing import Optional, Dict, List, Any
from app.config import settings

class GenukaClient:
    def __init__(self):
        self.base_url = settings.GENUKA_API_URL
        self.client_id = settings.GENUKA_CLIENT_ID
        self.client_secret = settings.GENUKA_CLIENT_SECRET
        self.redirect_uri = settings.GENUKA_REDIRECT_URI

    def exchange_code_for_token(self, code: str) -> Dict[str, Any]:
        """
        Exchange authorization code for tokens.
        POST /oauth/token
        """
        url = f"{self.base_url}/oauth/token"
        payload = {
            'grant_type': 'authorization_code',
            'code': code,
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'redirect_uri': self.redirect_uri,
        }

        response = requests.post(url, json=payload)
        response.raise_for_status()
        return response.json()

    def get_company_info(self, access_token: str) -> Dict[str, Any]:
        """
        Get merchant info.
        GET /api/v1/companies
        Returns the first element of the list.
        """
        url = f"{self.base_url}/api/v1/companies"
        headers = {'Authorization': f'Bearer {access_token}'}

        response = requests.get(url, headers=headers)
        response.raise_for_status()

        data = response.json()
        if isinstance(data, list) and len(data) > 0:
            return data[0]
        # Fallback or empty if not found, depending on API behavior
        return {}

    def get_orders(self, access_token: str) -> List[Dict[str, Any]]:
        """
        Get orders for metrics.
        GET /api/v1/orders?limit=1000&sort=-created_at
        """
        url = f"{self.base_url}/api/v1/orders"
        params = {
            'limit': 1000,
            'sort': '-created_at'
        }
        headers = {'Authorization': f'Bearer {access_token}'}

        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            data = response.json()
            # Depending on Genuka API format, it might be paginated or a list inside a key
            # Assuming list for now based on prompt description "Retourne une liste" implies direct list or standard pagination
            # If it's standard pagination (e.g. { data: [...] }), we need to adjust.
            # The boilerplate had `response.json()` returning data directly in `get_company_info`
            if isinstance(data, dict) and 'data' in data:
                return data['data']
            return data if isinstance(data, list) else []
        except Exception:
            return []

    def get_customers(self, access_token: str) -> List[Dict[str, Any]]:
        """
        Get customers for metrics.
        GET /api/v1/customers
        """
        url = f"{self.base_url}/api/v1/customers"
        headers = {'Authorization': f'Bearer {access_token}'}

        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            data = response.json()
            if isinstance(data, dict) and 'data' in data:
                return data['data']
            return data if isinstance(data, list) else []
        except Exception:
            return []
