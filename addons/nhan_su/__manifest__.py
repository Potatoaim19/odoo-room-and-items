# -*- coding: utf-8 -*-
{
    'name': 'Nhân sự',
    'version': '1.0',
    'summary': 'Quản lý nhân sự cơ bản',
    'category': 'Human Resources',
    'author': 'FIT DNU',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/nhan_vien.xml',
        'views/menu.xml',
        'demo/nhan_su_demo.xml', # Chuyển lên đây để nạp ngay
    ],
    'application': True,
    'installable': True,
    'license': 'LGPL-3',
}
