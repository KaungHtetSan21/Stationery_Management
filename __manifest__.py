{
    'name': 'Stationery Management',
    'version': '16.0.1.0.0',
    'summary': 'Stationery Request and Management System',
    'description': """
Stationery Management System

Phase 1:
- Stationery Item Master
- Stationery Request (HR → GM Approval)
- Vendor visibility (read-only)

Future Phases:
- Dispatch & Receiving
- Stock & Location Management
    """,
    'author': 'UMG',
    'website': '',
    'category': 'Operations',
    'license': 'LGPL-3',

    'depends': [
        'base',
        'mail',
        'hr',
        'uom',
        'product',
    ],

    'data': [
        'security/stationery_groups.xml',
        'security/ir.model.access.csv',
        'security/stationery_security.xml',

        'views/stationery_item_views.xml',
        'views/stationery_request_views.xml',
        'views/stationery_dispatch_views.xml',

        'data/sequence.xml',
        'data/demo_users.xml',
        'data/hr_employee_demo.xml',
        'data/demo_items.xml',
        'data/demo_requests.xml',
    ],

    'installable': True,
    'application': True,
    'auto_install': False,
}
