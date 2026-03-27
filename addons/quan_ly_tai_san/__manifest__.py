{
    'name': 'Quản lý tài sản',
    'version': '1.0',
    'summary': 'Quản lý tài sản, thiết bị, vật tư',
    'category': 'Operations',
    'author': 'FIT DNU',
    'depends': ['base', 'nhan_su', 'phong_hop'],
    'data': [
        'security/ir.model.access.csv',
        'views/tai_san_views.xml',
        'views/giao_tai_san_views.xml',
        'views/menu.xml',
        'demo/tai_san_demo.xml', # Chuyển lên đây
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
