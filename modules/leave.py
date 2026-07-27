"""
Leave module for PiHR API
"""

from modules.utils import fetch_api, get_month_start, get_month_end

def get_leave_balance(page_size=10, page_number=0, wing_id='', branch_id='', department_id='', q=''):
    """
    Get employee current leave status
    API: /leave-dashboards/employee-current-leave-status
    """
    params = {
        'page_size': page_size,
        'page_number': page_number,
        'wing_id': wing_id,
        'branch_id': branch_id,
        'department_id': department_id,
        'q': q
    }
    return fetch_api('leave-dashboards/employee-current-leave-status', params)

def get_leave_calendar(from_date=None, to_date=None, branch_id='', department_id='', leave_type_id=''):
    """
    Get leave calendar
    API: /leave-dashboards/leave-calendar
    """
    if not from_date:
        from_date = get_month_start()
    if not to_date:
        to_date = get_month_end()
    
    params = {
        'from_date': from_date,
        'to_date': to_date,
        'branch_id': branch_id,
        'department_id': department_id,
        'leave_type_id': leave_type_id
    }
    return fetch_api('leave-dashboards/leave-calendar', params)

def get_leave_types():
    """
    Get leave types dropdown
    API: /leave-types/dropdown
    """
    return fetch_api('leave-types/dropdown')

def get_leave_application():
    """
    Get leave applications
    API: /leave-applications
    """
    return fetch_api('leave-applications')

def get_visit_application():
    """
    Get visit applications
    API: /visit-applications
    """
    return fetch_api('visit-applications')

def get_leave_policy():
    """
    Get leave policy
    API: /leave-policy
    """
    return fetch_api('leave-policy')

def get_leave_encashment():
    """
    Get leave encashment
    API: /leave-encashment
    """
    return fetch_api('leave-encashment')