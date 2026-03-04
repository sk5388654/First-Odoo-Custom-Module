{
    'name': "todo_module",

    'summary': "Manage tasks and React portal integration",

    'description': """
This module allows creating, viewing, and managing tasks with a React-based portal integrated into Odoo.
""",
    
    'author': "My Company",
    'website': "https://www.yourcompany.com",

    'category': 'Uncategorized',
    'version': '0.1',

    # Dependencies
    'depends': ['base', 'sale', 'website'],

    # Always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
        'views/todo.xml',
        'views/sale_order_views.xml',
        'views/react_portal_template.xml',
        'data/sequence.xml',
        'views/todo_report.xml',
    ],

    # Only loaded in demo mode
    'demo': [
        'demo/demo.xml',
    ],

    # Post-init hook to build React app on module install
    'post_init_hook': 'todo_module.Hooks.hooks.build_react_app',

    'installable': True,
    'application': True,
}