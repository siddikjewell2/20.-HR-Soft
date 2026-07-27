"""
Salary module for PiHR API
"""

from modules.utils import fetch_api, get_past_date

def get_claim_info(from_date=None):
    """
    Get claim information
    API: /dashboard/month-wise-claim-information
    """
    if not from_date:
        from_date = get_past_date(90)
    
    params = {'from_date': from_date}
    return fetch_api('dashboard/month-wise-claim-information', params)

def get_salary_structure(employee_id=None):
    """
    Get salary structure
    API: /salary-structure
    """
    params = {}
    if employee_id:
        params['employee_id'] = employee_id
    return fetch_api('salary-structure', params)

def get_salary_generation():
    """
    Get salary generation
    API: /salary-generation
    """
    return fetch_api('salary-generation')

def get_advance_salary():
    """
    Get advance salary
    API: /advance-salary
    """
    return fetch_api('advance-salary')

def get_bonus_policy():
    """
    Get bonus policy
    API: /bonus-policy
    """
    return fetch_api('bonus-policy')

def get_gratuity_policy():
    """
    Get gratuity policy
    API: /gratuity-policy
    """
    return fetch_api('gratuity-policy')

def get_claim_category():
    """
    Get claim category
    API: /claim-category
    """
    return fetch_api('claim-category')