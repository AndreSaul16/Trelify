import requests
from typing import Any, Dict, Optional

class TrelloClient:
    BASE_URL = "https://api.trello.com/1"

    def __init__(self, api_key: str, token: str):
        self.auth_params = {
            'key': api_key,
            'token': token
        }

    def _request(self, method: str, endpoint: str, params: Dict[str, Any] = None, data: Dict[str, Any] = None) -> Any:
        url = f"{self.BASE_URL}{endpoint}"
        if params is None:
            params = {}
        params.update(self.auth_params)
        
        response = requests.request(method, url, params=params, json=data)
        response.raise_for_status()
        return response.json()

    def create_board(self, name: str, description: Optional[str] = None) -> Dict[str, Any]:
        params = {'name': name}
        if description:
            params['desc'] = description
        return self._request('POST', '/boards', params=params)

    def get_board(self, board_id: str) -> Dict[str, Any]:
        return self._request('GET', f'/boards/{board_id}')

    def get_lists_on_board(self, board_id: str) -> list[Dict[str, Any]]:
        return self._request('GET', f'/boards/{board_id}/lists')

    def create_list(self, board_id: str, name: str) -> Dict[str, Any]:
        params = {'name': name, 'idBoard': board_id}
        return self._request('POST', '/lists', params=params)

    def create_card(self, list_id: str, name: str, description: Optional[str] = None) -> Dict[str, Any]:
        params = {'name': name, 'idList': list_id}
        if description:
            params['desc'] = description
        return self._request('POST', '/cards', params=params)
    
    def add_checklist(self, card_id: str, name: str) -> Dict[str, Any]:
        params = {'name': name, 'idCard': card_id}
        return self._request('POST', '/checklists', params=params)

    def add_checklist_item(self, checklist_id: str, name: str, checked: bool = False) -> Dict[str, Any]:
        params = {'name': name, 'checked': 'true' if checked else 'false'}
        return self._request('POST', f'/checklists/{checklist_id}/checkItems', params=params)
