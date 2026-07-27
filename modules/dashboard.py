"""
Dashboard module - combines all modules
"""

from modules.auth import get_user_session, get_notifications, get_user_quick_links
from modules.attendance import get_today_attendance, get_attendance_summary, get_missed_attendance, get_daily_attendance
from modules.leave import get_leave_balance, get_leave_calendar, get_leave_types
from modules.salary import get_claim_info
from modules.employee import get_branches, get_departments, get_department_units
from modules.utils import fetch_api

def get_dashboard_data():
    """
    Get all dashboard data
    """
    # Define all API endpoints to fetch
    endpoints = {
        'user': {'endpoint': 'pihr-web/user-sessions'},
        'notifications': {'endpoint': 'my-dashboard/notifications'},
        'quick_links': {'endpoint': 'users/user-quick-links'},
        'branches': {'endpoint': 'branches/dropdown'},
        'departments': {'endpoint': 'departments/department-sli'},
        'department_units': {'endpoint': 'department-units/dropdown'},
        'cards': {'endpoint': 'dashboard/card-wise-summaries'},
        'today_attendance': {'endpoint': 'attendance-dashboards/today-attendances', 'params': {'page_size': 10}},
        'claim': {'endpoint': 'dashboard/month-wise-claim-information', 'params': {'from_date': get_past_date(90)}},
        'attendance_summary': {'endpoint': 'attendance-dashboards/attendance-summaries-by-date-range', 'params': {
            'from_date': get_past_date(30),
            'to_date': get_current_date()
        }},
        'notices': {'endpoint': 'dashboard/notices'},
        'leave_balance': {'endpoint': 'leave-dashboards/employee-current-leave-status', 'params': {'page_size': 10}},
        'missed_attendance': {'endpoint': 'attendance-dashboards/missed-attendances', 'params': {
            'from_date': get_past_date(15),
            'to_date': get_current_date(),
            'page_size': 10
        }},
        'task_status': {'endpoint': 'dashboard/task-status-overviews'},
        'leave_types': {'endpoint': 'leave-types/dropdown'},
        'leave_calendar': {'endpoint': 'leave-dashboards/leave-calendar', 'params': {
            'from_date': get_month_start(),
            'to_date': get_month_end()
        }},
        'daily_attendance': {'endpoint': 'daily-attendance', 'params': {
            'page_size': 10,
            'page_number': 1,
            'from_date': get_current_date(),
            'to_date': get_current_date(),
            'employee_type_id': 1
        }}
    }
    
    # Fetch all data
    from modules.utils import fetch_multiple_apis
    return fetch_multiple_apis(endpoints)