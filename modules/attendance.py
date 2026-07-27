"""
Attendance module for PiHR API
"""

import os
import pandas as pd
from datetime import datetime
from werkzeug.utils import secure_filename
from flask import current_app

from modules.utils import fetch_api, get_current_date, get_past_date

# ============================
# ALLOWED FILE EXTENSIONS
# ============================
ALLOWED_EXTENSIONS = {'xlsx', 'xls', 'csv'}

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ============================
# EXISTING API FUNCTIONS
# ============================

def get_daily_attendance(page_size=10, page_number=1, from_date=None, to_date=None, employee_type_id=1):
    """Get daily attendance records"""
    if not from_date:
        from_date = get_current_date()
    if not to_date:
        to_date = get_current_date()
    
    params = {
        'page_size': page_size,
        'page_number': page_number,
        'from_date': from_date,
        'to_date': to_date,
        'employee_type_id': employee_type_id
    }
    return fetch_api('daily-attendance', params)

def get_today_attendance(q='', flag='', page_size=10):
    """Get today's attendance"""
    params = {
        'q': q,
        'flag': flag,
        'page_size': page_size
    }
    return fetch_api('attendance-dashboards/today-attendances', params)

def get_attendance_summary(from_date=None, to_date=None):
    """Get attendance summary by date range"""
    if not from_date:
        from_date = get_past_date(30)
    if not to_date:
        to_date = get_current_date()
    
    params = {
        'from_date': from_date,
        'to_date': to_date
    }
    return fetch_api('attendance-dashboards/attendance-summaries-by-date-range', params)

def get_missed_attendance(from_date=None, to_date=None, page_size=10):
    """Get missed attendance records"""
    if not from_date:
        from_date = get_past_date(15)
    if not to_date:
        to_date = get_current_date()
    
    params = {
        'from_date': from_date,
        'to_date': to_date,
        'page_size': page_size
    }
    return fetch_api('attendance-dashboards/missed-attendances', params)

# ============================
# NEW: ATTENDANCE APPROVAL FUNCTIONS
# ============================

def get_attendance_approval_status_dropdown():
    """
    Get attendance approval status dropdown options
    API: /attendance-approvals/attenance-approval-status-dropdown
    Returns: [{"value":"1","text":"Pending"}, {"value":"2","text":"Approved"}, ...]
    """
    return fetch_api('attendance-approvals/attenance-approval-status-dropdown')

def get_attendance_approvals(page_size=10, page_number=1, from_date=None, to_date=None, status=None, q=None):
    """
    Get attendance approvals with filters
    API: /attendance-approvals
    """
    params = {
        'page_size': page_size,
        'page_number': page_number
    }
    
    if from_date:
        params['from_date'] = from_date
    if to_date:
        params['to_date'] = to_date
    if status:
        params['status'] = status
    if q:
        params['q'] = q
    
    return fetch_api('attendance-approvals', params)

def get_pending_attendance_approvals(page_size=10, page_number=1):
    """
    Get pending attendance approvals only
    """
    return get_attendance_approvals(page_size, page_number, status='1')  # status 1 = Pending

def approve_attendance(approval_id, remarks=None):
    """
    Approve an attendance request
    API: /attendance-approvals/approve
    """
    data = {
        'id': approval_id,
        'remarks': remarks or 'Approved'
    }
    return fetch_api('attendance-approvals/approve', method='POST', data=data)

def reject_attendance(approval_id, remarks=None):
    """
    Reject an attendance request
    API: /attendance-approvals/reject
    """
    data = {
        'id': approval_id,
        'remarks': remarks or 'Rejected'
    }
    return fetch_api('attendance-approvals/reject', method='POST', data=data)

def get_attendance_approval_statistics():
    """
    Get statistics for attendance approvals
    Returns: {pending: 5, approved: 10, rejected: 2, total: 17}
    """
    try:
        # Get all approvals with pagination
        result = get_attendance_approvals(page_size=100, page_number=1)
        
        if result and result.get('data'):
            stats = {
                'pending': 0,
                'approved': 0,
                'rejected': 0,
                'discarded': 0,
                'total': len(result['data'])
            }
            
            for item in result['data']:
                status = item.get('status', '').lower()
                if status == 'pending':
                    stats['pending'] += 1
                elif status == 'approved':
                    stats['approved'] += 1
                elif status == 'rejected':
                    stats['rejected'] += 1
                elif status == 'discarded':
                    stats['discarded'] += 1
            
            return stats
        
        return {'pending': 0, 'approved': 0, 'rejected': 0, 'discarded': 0, 'total': 0}
        
    except Exception as e:
        print(f"Error getting approval statistics: {e}")
        return {'pending': 0, 'approved': 0, 'rejected': 0, 'discarded': 0, 'total': 0}

# ============================
# EXISTING UPLOAD FUNCTIONS
# ============================

def validate_attendance_data(df):
    """
    Validate uploaded attendance data format
    Returns: (is_valid, errors, processed_data)
    """
    errors = []
    processed_data = []
    
    # Required columns
    required_columns = ['Employee Code', 'Employee Name', 'Date', 'In Time', 'Out Time']
    
    # Check if all required columns exist
    for col in required_columns:
        if col not in df.columns:
            errors.append(f"Missing column: {col}")
    
    if errors:
        return False, errors, None
    
    # Validate each row
    for index, row in df.iterrows():
        row_errors = []
        row_data = {}
        
        # Validate Date (DD/MM/YYYY)
        date_str = str(row.get('Date', '')).strip()
        try:
            date_obj = datetime.strptime(date_str, '%d/%m/%Y')
            row_data['date'] = date_obj.strftime('%Y-%m-%d')
        except ValueError:
            row_errors.append(f"Row {index+2}: Invalid date format '{date_str}'. Use DD/MM/YYYY")
        
        # Validate In Time (HH:MM AM/PM)
        in_time_str = str(row.get('In Time', '')).strip()
        try:
            in_time_obj = datetime.strptime(in_time_str, '%I:%M %p')
            row_data['in_time'] = in_time_obj.strftime('%H:%M:%S')
        except ValueError:
            row_errors.append(f"Row {index+2}: Invalid In Time format '{in_time_str}'. Use HH:MM AM/PM")
        
        # Validate Out Time (DD/MM/YYYY HH:MM AM/PM)
        out_time_str = str(row.get('Out Time', '')).strip()
        try:
            out_time_obj = datetime.strptime(out_time_str, '%d/%m/%Y %I:%M %p')
            row_data['out_time'] = out_time_obj.strftime('%Y-%m-%d %H:%M:%S')
        except ValueError:
            row_errors.append(f"Row {index+2}: Invalid Out Time format '{out_time_str}'. Use DD/MM/YYYY HH:MM AM/PM")
        
        # Employee Code
        row_data['employee_code'] = str(row.get('Employee Code', '')).strip()
        row_data['employee_name'] = str(row.get('Employee Name', '')).strip()
        
        if row_errors:
            errors.extend(row_errors)
        else:
            processed_data.append(row_data)
    
    return len(errors) == 0, errors, processed_data

def process_uploaded_file(file_path):
    """
    Process uploaded Excel/CSV file
    Returns: (success, message, data)
    """
    try:
        # Read file based on extension
        file_ext = file_path.rsplit('.', 1)[1].lower()
        
        if file_ext == 'csv':
            df = pd.read_csv(file_path)
        else:  # xlsx or xls
            df = pd.read_excel(file_path)
        
        # Validate data
        is_valid, errors, processed_data = validate_attendance_data(df)
        
        if is_valid:
            return {
                'success': True,
                'message': f'Successfully processed {len(processed_data)} records',
                'data': processed_data,
                'total_records': len(processed_data)
            }
        else:
            return {
                'success': False,
                'message': 'Validation failed',
                'errors': errors,
                'data': None
            }
            
    except Exception as e:
        return {
            'success': False,
            'message': f'Error processing file: {str(e)}',
            'errors': [str(e)],
            'data': None
        }

def download_template():
    """Generate and return attendance template as DataFrame"""
    template_data = {
        'Employee Code': ['EMP001', 'EMP002', 'EMP003'],
        'Employee Name': ['John Doe', 'Jane Smith', 'Bob Johnson'],
        'Date': ['27/07/2026', '27/07/2026', '27/07/2026'],
        'In Time': ['09:00 AM', '09:15 AM', '09:30 AM'],
        'Out Time': ['27/07/2026 06:00 PM', '27/07/2026 06:15 PM', '27/07/2026 06:30 PM']
    }
    return pd.DataFrame(template_data)

def get_upload_requirements():
    """Get upload requirements for display"""
    return {
        'date_format': 'DD/MM/YYYY (e.g., 20/04/2024)',
        'in_time_format': 'HH:MM AM/PM (e.g., 10:15 AM)',
        'out_time_format': 'DD/MM/YYYY HH:MM AM/PM (e.g., 20/04/2024 10:15 AM)',
        'file_types': ['.xlsx', '.xls', '.csv'],
        'required_columns': ['Employee Code', 'Employee Name', 'Date', 'In Time', 'Out Time']
    }