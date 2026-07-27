"""
Utility functions for API calls and data processing
"""

import requests
import json
from datetime import datetime, timedelta
from flask import jsonify
from config import Config

def fetch_api(endpoint, params=None, method='GET', data=None):
    """
    Generic API fetch function
    """
    url = f"{Config.API_BASE_URL}/{endpoint}"
    headers = Config.HEADERS.copy()
    
    try:
        if method.upper() == 'GET':
            response = requests.get(url, headers=headers, params=params, timeout=10)
        elif method.upper() == 'POST':
            response = requests.post(url, headers=headers, json=data, timeout=10)
        elif method.upper() == 'PUT':
            response = requests.put(url, headers=headers, json=data, timeout=10)
        elif method.upper() == 'DELETE':
            response = requests.delete(url, headers=headers, timeout=10)
        else:
            raise ValueError(f"Unsupported method: {method}")
        
        response.raise_for_status()
        return response.json()
    
    except requests.exceptions.RequestException as e:
        print(f"API Error [{endpoint}]: {e}")
        return {
            'success': False,
            'error': str(e),
            'endpoint': endpoint,
            'status_code': getattr(e.response, 'status_code', None)
        }
    except json.JSONDecodeError as e:
        return {
            'success': False,
            'error': f'Invalid JSON response: {str(e)}',
            'endpoint': endpoint
        }

def fetch_multiple_apis(api_configs):
    """
    Fetch multiple APIs in parallel
    """
    results = {}
    for name, config in api_configs.items():
        endpoint = config.get('endpoint')
        params = config.get('params', {})
        method = config.get('method', 'GET')
        data = config.get('data', None)
        results[name] = fetch_api(endpoint, params, method, data)
    return results

def format_date(date_str, format='%d-%m-%Y'):
    """Format date string"""
    if not date_str:
        return ''
    try:
        dt = datetime.strptime(date_str, format)
        return dt.strftime('%d-%m-%Y')
    except:
        return date_str

def get_current_date():
    """Get current date in DD-MM-YYYY format"""
    return datetime.now().strftime('%d-%m-%Y')

def get_past_date(days=30):
    """Get past date in DD-MM-YYYY format"""
    return (datetime.now() - timedelta(days=days)).strftime('%d-%m-%Y')

def get_month_start():
    """Get first day of current month"""
    return datetime.now().replace(day=1).strftime('%d-%m-%Y')

def get_month_end():
    """Get last day of current month"""
    next_month = datetime.now().replace(day=28) + timedelta(days=4)
    return (next_month - timedelta(days=next_month.day)).strftime('%d-%m-%Y')

def get_status_badge(status):
    """Get status badge class"""
    status_map = {
        'Absent': 'absent',
        'Present': 'present',
        'Extreme Delay': 'extreme',
        'Delay': 'delay',
        'Leave': 'leave',
        'Late': 'delay',
        'On Time': 'present',
        'Weekend': 'weekend',
        'Holiday': 'holiday'
    }
    return status_map.get(status, 'absent')

def get_employee_initials(name):
    """Get initials from employee name"""
    if not name:
        return 'U'
    parts = name.split()
    if len(parts) >= 2:
        return f"{parts[0][0]}{parts[-1][0]}".upper()
    return name[:2].upper()