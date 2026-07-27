"""
Employee module for PiHR API
"""

from modules.utils import fetch_api

def get_employee_list(page_size=10, page_number=0, q='', branch_id='', department_id=''):
    """
    Get employee list
    API: /employee-list
    """
    params = {
        'page_size': page_size,
        'page_number': page_number,
        'q': q,
        'branch_id': branch_id,
        'department_id': department_id
    }
    return fetch_api('employee-list', params)

def get_employee_details(employee_id):
    """
    Get employee details
    API: /employee-details
    """
    return fetch_api(f'employee-details/{employee_id}')

def get_departments():
    """
    Get departments dropdown
    API: /departments/department-sli
    """
    return fetch_api('departments/department-sli')

def get_branches():
    """
    Get branches dropdown
    API: /branches/dropdown
    """
    return fetch_api('branches/dropdown')

def get_department_units():
    """
    Get department units dropdown
    API: /department-units/dropdown
    """
    return fetch_api('department-units/dropdown')

def get_designations():
    """
    Get designations
    API: /designations
    """
    return fetch_api('designations')

def get_organogram():
    """
    Get organogram
    API: /organogram
    """
    return fetch_api('organogram')

def get_employee_documents(employee_id):
    """
    Get employee documents
    API: /employee-documents
    """
    return fetch_api(f'employee-documents/{employee_id}')