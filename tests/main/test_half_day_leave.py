from datetime import date

from flask import g, has_app_context

from app.extensions import db
from app.models.hr import LeaveRequest, LeaveType
from app.models.user import EmployeeProfile, User
from app.services.hr import (
    adjust_leave_balance, apply_approved_leave_balance, get_or_create_leave_balance,
    restore_cancelled_leave_balance,
)
from app.services.seed import seed_reference_data


def _sign_in(client, user):
    with client.session_transaction() as session:
        session["_user_id"] = str(user.id)
        session["_fresh"] = True
    if has_app_context():
        g.pop("_login_user", None)


def _employee_with_manager(app):
    with app.app_context():
        seed_reference_data("admin123")
        manager = User.query.filter_by(username="admin").one()
        manager.must_change_password = False
        employee = User(username="half-day-employee", email="half@example.test", must_change_password=False)
        employee.set_password("password")
        db.session.add(employee)
        db.session.flush()
        db.session.add(EmployeeProfile(
            user_id=employee.id, full_name="Half Day Employee", date_of_joining=date(2025, 1, 1),
            reporting_officer_id=manager.id,
        ))
        db.session.commit()
        annual = LeaveType.query.filter_by(code="ANNUAL").one()
        casual = LeaveType.query.filter_by(code="CASUAL").one()
        casual_balance = get_or_create_leave_balance(employee, casual, date.today().year)
        adjust_leave_balance(casual_balance, 1.0, "Test casual entitlement", manager)
        db.session.commit()
        return employee.id, annual.id, casual.id


def _request(client, leave_type_id, *, session="morning", start="2026-11-16", end=""):
    return client.post("/leave", data={
        "duration_type": "half_day", "half_day_session": session,
        "half_day_leave_type": leave_type_id, "start_date": start, "end_date": end,
        "reason": "Medical appointment",
    })


def test_half_day_submission_uses_selected_annual_or_casual_balance(client, app):
    employee_id, annual_id, casual_id = _employee_with_manager(app)
    with app.app_context():
        _sign_in(client, db.session.get(User, employee_id))
    assert _request(client, annual_id, session="morning").status_code == 302
    assert _request(client, casual_id, session="afternoon", start="2026-11-17").status_code == 302
    with app.app_context():
        items = LeaveRequest.query.order_by(LeaveRequest.start_date).all()
        assert [(item.leave_type_id, item.days, item.duration_type, item.half_day_session) for item in items] == [
            (annual_id, 0.5, "half_day", "morning"),
            (casual_id, 0.5, "half_day", "afternoon"),
        ]
        assert items[0].days_label == "0.5 day"
        for item in items:
            item.status = "approved"
            apply_approved_leave_balance(item)
        db.session.commit()
        annual_balance = get_or_create_leave_balance(db.session.get(User, employee_id), db.session.get(LeaveType, annual_id), 2026)
        casual_balance = get_or_create_leave_balance(db.session.get(User, employee_id), db.session.get(LeaveType, casual_id), 2026)
        assert annual_balance.utilized_days == 0.5
        assert casual_balance.utilized_days == 0.5
        items[0].status = "cancelled"
        restore_cancelled_leave_balance(items[0])
        assert annual_balance.utilized_days == 0.0


def test_half_day_rejects_missing_session_insufficient_balance_and_invalid_end_date(client, app):
    employee_id, annual_id, casual_id = _employee_with_manager(app)
    with app.app_context():
        _sign_in(client, db.session.get(User, employee_id))
    missing_session = _request(client, annual_id, session="")
    assert missing_session.status_code == 302
    assert b"Choose Morning or Afternoon" in client.get("/leave").data
    invalid_end = _request(client, annual_id, session="morning", start="2026-11-18", end="2026-11-19")
    assert invalid_end.status_code == 302
    assert b"same date" in client.get("/leave").data
    with app.app_context():
        casual = db.session.get(LeaveType, casual_id)
        balance = get_or_create_leave_balance(db.session.get(User, employee_id), casual, 2026)
        balance.adjustment_days = -10
        db.session.commit()
    insufficient = _request(client, casual_id, session="morning", start="2026-11-20")
    assert insufficient.status_code == 302
    assert b"0.5 day is required" in client.get("/leave").data
    with app.app_context():
        assert LeaveRequest.query.count() == 0


def test_half_day_overlap_allows_opposite_session_but_rejects_duplicate_and_full_day(client, app):
    employee_id, annual_id, _casual_id = _employee_with_manager(app)
    with app.app_context():
        _sign_in(client, db.session.get(User, employee_id))
    assert _request(client, annual_id, session="morning", start="2026-11-23").status_code == 302
    assert _request(client, annual_id, session="afternoon", start="2026-11-23").status_code == 302
    assert _request(client, annual_id, session="morning", start="2026-11-23").status_code == 302
    assert b"already have a morning" in client.get("/leave").data
    full = client.post("/leave", data={
        "duration_type": "full_day", "leave_type": annual_id,
        "start_date": "2026-11-23", "end_date": "2026-11-23",
    })
    assert full.status_code == 302
    assert b"overlaps" in client.get("/leave").data
    with app.app_context():
        assert LeaveRequest.query.count() == 2


def test_full_day_records_remain_full_day_and_history_explains_half_day(client, app):
    employee_id, annual_id, _casual_id = _employee_with_manager(app)
    with app.app_context():
        item = LeaveRequest(user_id=employee_id, leave_type_id=annual_id, start_date=date(2026, 11, 24), end_date=date(2026, 11, 24), days=1)
        db.session.add(item)
        db.session.commit()
        _sign_in(client, db.session.get(User, employee_id))
    response = client.get("/leave")
    assert b"Full Day" in response.data
    assert b"1 day" in response.data
