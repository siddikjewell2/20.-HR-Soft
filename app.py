"""
PiHR Dashboard - Mock Data Version
No API required - All data is simulated
"""

import os
from datetime import datetime, timedelta
import random
from flask import Flask, render_template, jsonify, request, send_file
from flask_cors import CORS
from io import BytesIO
import pandas as pd

# ============================
# INITIALIZE FLASK APP
# ============================

app = Flask(__name__)
CORS(app)
app.config['SECRET_KEY'] = 'mock-secret-key-12345'
app.config['DEBUG'] = True

# ============================
# MOCK DATA GENERATORS
# ============================

def get_mock_user():
    """Mock user data"""
    return {
        'success': True,
        'data': {
            'id': 1,
            'full_name': 'Admin User',
            'first_name': 'Admin',
            'last_name': 'User',
            'email': 'admin@pihr.xyz',
            'profile_image': 'https://ik.imagekit.io/bwh9zd8ujsy/user.png',
            'payment_due': True,
            'payment_due_days': 7,
            'role': 'Super Admin'
        }
    }

def get_mock_notifications():
    """Mock notifications"""
    return {
        'success': True,
        'data': [
            {'id': 1, 'title': 'New attendance request', 'created_at': '2026-07-27 09:30 AM', 'is_read': False},
            {'id': 2, 'title': 'Leave application pending', 'created_at': '2026-07-27 08:15 AM', 'is_read': False},
            {'id': 3, 'title': 'Salary generated for July', 'created_at': '2026-07-26 06:00 PM', 'is_read': True}
        ]
    }

def get_mock_cards():
    """Mock summary cards data"""
    cards = [
        {'title': 'On leave today', 'value': 2, 'icon': 'fa-calendar-day'},
        {'title': 'On leave tomorrow', 'value': 1, 'icon': 'fa-calendar-plus'},
        {'title': 'Pending Leave Application', 'value': 5, 'icon': 'fa-file-pen'},
        {'title': 'Pending Break Time Recon.', 'value': 0, 'icon': 'fa-clock'},
        {'title': 'Upcoming Birthdays', 'value': 3, 'icon': 'fa-cake-candles'},
        {'title': 'Pending Attendance Approval', 'value': 4, 'icon': 'fa-check-circle'},
        {'title': 'Monthly Claim Amount', 'value': 25000, 'icon': 'fa-file-invoice-dollar'},
        {'title': 'Monthly Disburse Amount', 'value': 850000, 'icon': 'fa-hand-holding-dollar'},
        {'title': 'Pending Attendance Recon.', 'value': 1, 'icon': 'fa-rotate'},
        {'title': 'On visit today', 'value': 3, 'icon': 'fa-people-arrows'},
        {'title': 'On visit tomorrow', 'value': 2, 'icon': 'fa-people-arrows'},
        {'title': 'Pending Visit Application', 'value': 0, 'icon': 'fa-file-signature'},
        {'title': 'On Break Now', 'value': 1, 'icon': 'fa-mug-saucer'},
        {'title': 'Status To Be Effective', 'value': 0, 'icon': 'fa-hourglass-half'},
        {'title': 'Pending Advance Salary', 'value': 2, 'icon': 'fa-money-bill-trend-up'},
        {'title': 'Pending Profile Image', 'value': 5, 'icon': 'fa-image'}
    ]
    return {'success': True, 'data': cards}

def get_mock_today_attendance():
    """Mock today's attendance"""
    employees = [
        {'id': 1, 'name': 'Md Reazul Islam', 'designation': 'Project Manager', 'branch': 'Head Office', 
         'in_time': None, 'out_time': None, 'status': 'Absent', 'image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/105427.jpeg'},
        {'id': 2, 'name': 'Major Md Abul Hannan', 'designation': 'Director', 'branch': 'Head Office',
         'in_time': None, 'out_time': None, 'status': 'Absent', 'image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/107494.jpeg'},
        {'id': 3, 'name': 'Mahabub Hossan', 'designation': 'Supervisor', 'branch': 'Head Office',
         'in_time': None, 'out_time': None, 'status': 'Absent', 'image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/112742.jpeg'},
        {'id': 4, 'name': 'Md Mehedi Hasan', 'designation': 'Managing Director', 'branch': 'Head Office',
         'in_time': None, 'out_time': None, 'status': 'Absent', 'image': 'https://ik.imagekit.io/bwh9zd8ujsy/user.png'},
        {'id': 5, 'name': 'Abdur Rashid', 'designation': 'Operation Manager', 'branch': 'Head Office',
         'in_time': '10:50 AM', 'out_time': None, 'status': 'Extreme Delay', 'image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/105421.jpeg'},
        {'id': 6, 'name': 'Abul Hossain Chowdhury', 'designation': 'Not Defined', 'branch': 'Head Office',
         'in_time': '09:48 AM', 'out_time': None, 'status': 'Extreme Delay', 'image': 'https://ik.imagekit.io/bwh9zd8ujsy/user.png'},
        {'id': 7, 'name': 'Abu Bakar Siddique', 'designation': 'Asst. Manager IT', 'branch': 'Head Office',
         'in_time': '09:22 AM', 'out_time': None, 'status': 'Delay', 'image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/105432.jpeg'},
        {'id': 8, 'name': 'Sadman Abrar Chowdhury', 'designation': 'Sales', 'branch': 'Head Office',
         'in_time': '09:16 AM', 'out_time': None, 'status': 'Delay', 'image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/136394.jpeg'}
    ]
    return {'success': True, 'data': employees}

def get_mock_claim():
    """Mock claim data"""
    return {
        'success': True,
        'data': {
            'total_claim': 25000,
            'pending': 5000,
            'approved': 18000,
            'rejected': 2000
        }
    }

def get_mock_attendance_summary():
    """Mock attendance summary with 30 days of data"""
    data = []
    colors = ['#A853B0', '#12B76A', '#F04438', '#F79009', '#FDB022', '#AFA4F9', '#75D6E0']
    
    start_date = datetime(2026, 6, 27)
    for i in range(30):
        date = start_date + timedelta(days=i)
        # Random data with some pattern
        visit = random.randint(1, 5)
        present = random.randint(15, 25)
        absent = random.randint(8, 18)
        extreme_delay = random.randint(1, 6)
        delay = random.randint(2, 8)
        weekend = 1 if date.weekday() >= 5 else 0
        leave = random.randint(0, 3)
        
        data.append({
            'date': date.strftime('%d/%m'),
            'visit': visit,
            'present': present,
            'absent': absent,
            'extreme_delay': extreme_delay,
            'delay': delay,
            'weekend': weekend,
            'leave': leave
        })
    
    return {
        'success': True,
        'data': data,
        'from_date': '27-06-2026',
        'to_date': '27-07-2026'
    }

def get_mock_notices():
    """Mock notices"""
    return {
        'success': True,
        'data': [
            {'title': 'HR_Policy', 'created_at': '2026-07-21', 'description': 'HR Policy Update'},
            {'title': 'Ethics', 'created_at': '2026-06-11', 'description': 'Ethics Guidelines'},
            {'title': 'Values, Policies & Develop', 'created_at': '2026-06-11', 'description': 'Company Values'},
            {'title': 'What we should do-Action Plan-RootTO', 'created_at': '2026-06-11', 'description': 'From Chairman'}
        ]
    }

def get_mock_leave_balance():
    """Mock leave balance"""
    employees = [
        {'name': 'Abu Bakar Siddique', 'designation': 'Asst. Manager IT', 'leave_group': 'Permanent', 'remaining': 20, 'taken': 3},
        {'name': 'Abdur Rashid', 'designation': 'Operation Manager', 'leave_group': 'Permanent', 'remaining': 21, 'taken': 4},
        {'name': 'Kazi Abdul Hannan', 'designation': 'HR, Admin & Accts', 'leave_group': 'Permanent', 'remaining': 21, 'taken': 2},
        {'name': 'Md Reazul Islam', 'designation': 'Project Manager', 'leave_group': 'Permanent', 'remaining': 20, 'taken': 3},
        {'name': 'Nur Imam Miah', 'designation': 'Driver', 'leave_group': 'Permanent', 'remaining': 21, 'taken': 2},
        {'name': 'Mahabub Hossan', 'designation': 'Supervisor', 'leave_group': 'Permanent', 'remaining': 21, 'taken': 2},
        {'name': 'Md Ahosaduj Jaman', 'designation': 'Chairman', 'leave_group': 'Permanent', 'remaining': 23, 'taken': 0},
        {'name': 'Md Mehedi Hasan', 'designation': 'Managing Director', 'leave_group': 'Permanent', 'remaining': 23, 'taken': 0},
        {'name': 'Forhad Hossain', 'designation': 'Supervisor', 'leave_group': 'Permanent', 'remaining': 23, 'taken': 0}
    ]
    return {'success': True, 'data': employees}

def get_mock_missed_attendance():
    """Mock missed attendance"""
    employees = [
        {'date': 'Mon, Jul 27', 'name': 'All Shahriar', 'in_time': '08:58 AM', 'out_time': None},
        {'date': 'Mon, Jul 27', 'name': 'Abu Bakar Siddique', 'in_time': '09:22 AM', 'out_time': None},
        {'date': 'Mon, Jul 27', 'name': 'Abdur Rashid', 'in_time': '10:50 AM', 'out_time': None},
        {'date': 'Mon, Jul 27', 'name': 'Kazi Abdul Hannan', 'in_time': '08:32 AM', 'out_time': None},
        {'date': 'Mon, Jul 27', 'name': 'Rubel Rana', 'in_time': '09:13 AM', 'out_time': None},
        {'date': 'Mon, Jul 27', 'name': 'Md Reazul Islam', 'in_time': None, 'out_time': None},
        {'date': 'Mon, Jul 27', 'name': 'Sadman Abrar Chowdhury', 'in_time': '09:16 AM', 'out_time': None},
        {'date': 'Mon, Jul 27', 'name': 'Nur Imam Miah', 'in_time': '09:08 AM', 'out_time': None},
        {'date': 'Mon, Jul 27', 'name': 'Major Md Abul Hannan', 'in_time': None, 'out_time': None},
        {'date': 'Mon, Jul 27', 'name': 'Swo Kabir Hossain Mirda', 'in_time': '08:57 AM', 'out_time': None}
    ]
    return {
        'success': True,
        'data': employees,
        'from_date': '12-07-2026',
        'to_date': '27-07-2026'
    }

def get_mock_task_status():
    """Mock task status"""
    return {
        'success': True,
        'data': {
            'pending': 9,
            'in_progress': 1,
            'completed': 3,
            'total': 13
        }
    }

def get_mock_leave_calendar():
    """Mock leave calendar"""
    days = []
    for i in range(1, 32):
        day = {
            'day': i,
            'is_today': i == 27,
            'has_leave': i in [4, 5, 11, 12, 18, 19, 25, 26]
        }
        days.append(day)
    
    return {
        'success': True,
        'data': {
            'month': 'July 2026',
            'first_day': 3,  # Wednesday
            'days': days
        }
    }

def get_mock_attendance_approvals():
    """Mock attendance approvals"""
    approvals = [
        {'id': 1, 'employee_name': 'Md Reazul Islam', 'designation': 'Project Manager', 
         'date': '27-07-2026', 'in_time': '10:30 AM', 'out_time': '06:30 PM', 
         'status': 'Pending', 'remarks': 'Requested late arrival', 
         'profile_image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/105427.jpeg'},
        {'id': 2, 'employee_name': 'Abdur Rashid', 'designation': 'Operation Manager',
         'date': '27-07-2026', 'in_time': '09:00 AM', 'out_time': '05:00 PM',
         'status': 'Pending', 'remarks': 'Field visit',
         'profile_image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/105421.jpeg'},
        {'id': 3, 'employee_name': 'Abu Bakar Siddique', 'designation': 'Asst. Manager IT',
         'date': '26-07-2026', 'in_time': '09:30 AM', 'out_time': '06:00 PM',
         'status': 'Approved', 'remarks': 'Approved by manager',
         'profile_image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/105432.jpeg'},
        {'id': 4, 'employee_name': 'Mahabub Hossan', 'designation': 'Supervisor',
         'date': '26-07-2026', 'in_time': '08:45 AM', 'out_time': '05:30 PM',
         'status': 'Approved', 'remarks': None,
         'profile_image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/112742.jpeg'},
        {'id': 5, 'employee_name': 'Sadman Abrar Chowdhury', 'designation': 'Sales',
         'date': '25-07-2026', 'in_time': '10:00 AM', 'out_time': '07:00 PM',
         'status': 'Rejected', 'remarks': 'Invalid request',
         'profile_image': 'https://d3bzmy4d3wmab2.cloudfront.net/Production/PihrDocument/Employee/EmployeeImages/1401/136394.jpeg'}
    ]
    return {'success': True, 'data': approvals, 'total': 5}

# ============================
# ROUTES
# ============================

@app.route('/')
def index():
    """Dashboard home page"""
    data = {
        'user': get_mock_user(),
        'notifications': get_mock_notifications(),
        'cards': get_mock_cards(),
        'today_attendance': get_mock_today_attendance(),
        'claim': get_mock_claim(),
        'attendance_summary': get_mock_attendance_summary(),
        'notices': get_mock_notices(),
        'leave_balance': get_mock_leave_balance(),
        'missed_attendance': get_mock_missed_attendance(),
        'task_status': get_mock_task_status(),
        'leave_calendar': get_mock_leave_calendar()
    }
    return render_template('dashboard.html', data=data)

@app.route('/attendance/upload')
def upload_attendance_page():
    return render_template('upload_attendance.html')

@app.route('/attendance/approval')
def attendance_approval_page():
    return render_template('attendance_approval.html')

# ============================
# API ROUTES - MOCK
# ============================

@app.route('/api/dashboard/all')
def api_dashboard_all():
    return jsonify({
        'success': True,
        'data': {
            'user': get_mock_user(),
            'notifications': get_mock_notifications(),
            'cards': get_mock_cards(),
            'today_attendance': get_mock_today_attendance(),
            'claim': get_mock_claim(),
            'attendance_summary': get_mock_attendance_summary(),
            'notices': get_mock_notices(),
            'leave_balance': get_mock_leave_balance(),
            'missed_attendance': get_mock_missed_attendance(),
            'task_status': get_mock_task_status(),
            'leave_calendar': get_mock_leave_calendar()
        }
    })

@app.route('/api/attendance/approvals')
def api_attendance_approvals():
    return jsonify(get_mock_attendance_approvals())

@app.route('/api/attendance/approvals/status-dropdown')
def api_attendance_approval_status():
    return jsonify([
        {'value': '1', 'text': 'Pending'},
        {'value': '2', 'text': 'Approved'},
        {'value': '3', 'text': 'Rejected'},
        {'value': '4', 'text': 'Discarded'}
    ])

@app.route('/api/attendance/approvals/approve', methods=['POST'])
def api_approve_attendance():
    return jsonify({'success': True, 'message': 'Attendance approved successfully'})

@app.route('/api/attendance/approvals/reject', methods=['POST'])
def api_reject_attendance():
    return jsonify({'success': True, 'message': 'Attendance rejected successfully'})

@app.route('/api/attendance/approvals/stats')
def api_attendance_approval_stats():
    return jsonify({'pending': 2, 'approved': 2, 'rejected': 1, 'total': 5})

@app.route('/api/attendance/today')
def api_today_attendance():
    return jsonify(get_mock_today_attendance())

@app.route('/api/attendance/upload', methods=['POST'])
def api_upload_attendance():
    return jsonify({
        'success': True,
        'message': 'File uploaded successfully',
        'data': [
            {'employee_code': 'EMP001', 'employee_name': 'John Doe', 'date': '2026-07-27', 'in_time': '09:00:00', 'out_time': '2026-07-27 18:00:00'},
            {'employee_code': 'EMP002', 'employee_name': 'Jane Smith', 'date': '2026-07-27', 'in_time': '09:15:00', 'out_time': '2026-07-27 18:15:00'}
        ],
        'total_records': 2
    })

@app.route('/api/attendance/template', methods=['GET'])
def api_download_template():
    df = pd.DataFrame({
        'Employee Code': ['EMP001', 'EMP002'],
        'Employee Name': ['John Doe', 'Jane Smith'],
        'Date': ['27/07/2026', '27/07/2026'],
        'In Time': ['09:00 AM', '09:15 AM'],
        'Out Time': ['27/07/2026 06:00 PM', '27/07/2026 06:15 PM']
    })
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Attendance Template')
    output.seek(0)
    return send_file(output, mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                     as_attachment=True, download_name='attendance_template.xlsx')

@app.route('/api/attendance/requirements')
def api_requirements():
    return jsonify({
        'date_format': 'DD/MM/YYYY (e.g., 20/04/2024)',
        'in_time_format': 'HH:MM AM/PM (e.g., 10:15 AM)',
        'out_time_format': 'DD/MM/YYYY HH:MM AM/PM (e.g., 20/04/2024 10:15 AM)',
        'file_types': ['.xlsx', '.xls', '.csv'],
        'required_columns': ['Employee Code', 'Employee Name', 'Date', 'In Time', 'Out Time']
    })

@app.route('/api/user/session')
def api_user_session():
    return jsonify(get_mock_user())

@app.route('/api/user/notifications')
def api_notifications():
    return jsonify(get_mock_notifications())

@app.route('/api/leave/balance')
def api_leave_balance():
    return jsonify(get_mock_leave_balance())

@app.route('/api/leave/calendar')
def api_leave_calendar():
    return jsonify(get_mock_leave_calendar())

@app.route('/api/attendance/missed')
def api_missed_attendance():
    return jsonify(get_mock_missed_attendance())

@app.route('/api/attendance/summary')
def api_attendance_summary():
    return jsonify(get_mock_attendance_summary())

@app.route('/api/dashboard/notices')
def api_notices():
    return jsonify(get_mock_notices())

@app.route('/api/dashboard/task-status-overviews')
def api_task_status():
    return jsonify(get_mock_task_status())

@app.route('/api/salary/claim')
def api_claim():
    return jsonify(get_mock_claim())

@app.route('/api/employee/branches')
def api_branches():
    return jsonify([
        {'value': '1', 'text': 'Head Office'},
        {'value': '2', 'text': 'Khamarbari Corporation'}
    ])

@app.route('/api/employee/departments')
def api_departments():
    return jsonify([
        {'value': '1', 'text': 'IT'},
        {'value': '2', 'text': 'Sales'},
        {'value': '3', 'text': 'HR'}
    ])

@app.route('/api/leave/types')
def api_leave_types():
    return jsonify([
        {'value': '1', 'text': 'Annual Leave'},
        {'value': '2', 'text': 'Sick Leave'},
        {'value': '3', 'text': 'Casual Leave'}
    ])

# ============================
# ERROR HANDLERS
# ============================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'success': False, 'error': 'Resource not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'success': False, 'error': 'Internal server error'}), 500

# ============================
# RUN APP
# ============================

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)