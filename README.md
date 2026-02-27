# Workflow Tracker

Workflow Tracker is a role-based request and review management system built with Django.  
It models a structured lifecycle for user-submitted requests, including revision cycles, decision logging, and permission-controlled review workflows.

---

## Overview

This application demonstrates:

- Stateful workflow transitions  
- Role-based access control (Users vs. Reviewers)  
- Structured revision cycles  
- Decision audit logging  
- Queue-based review management  

The system simulates real-world approval workflows commonly found in enterprise, compliance, and government environments.

---

## Core Capabilities

### User

- Submit new requests  
- View personal request history  
- Revise requests returned for correction  
- Resubmit revisions for review  
- View complete decision history  

### Reviewer

- Access a pending review queue  
- Approve requests  
- Reject requests  
- Return requests for revision  
- Provide structured decision comments  

---

## Workflow States

Requests move through defined lifecycle states:

- **Pending**
- **Approved**
- **Rejected**
- **Needs Revision**

All actions are recorded in a Decision History table, creating a transparent audit trail.

---

## Architecture Notes

- Django authentication and Groups used for role separation  
- Explicit workflow state transitions enforced at the view level  
- Audit events stored via a related `RequestDecision` model  
- Reverse chronological decision history  
- Permission checks implemented at both view and template levels  

The application emphasizes backend logic integrity and workflow clarity over UI styling.

---

## Running Locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then visit:

```
http://127.0.0.1:8000/
```

---

## Purpose

This project was built as a portfolio demonstration of:

- Backend workflow system design  
- Access control patterns  
- Stateful lifecycle management  
- Structured audit logging  
- Clean Django view architecture  

It is intentionally focused on correctness and structure rather than frontend presentation.
